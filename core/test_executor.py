"""
Test Executor - Core execution engine for test cases
"""

import logging
from typing import Dict, Optional
from core.api_client import AviAPIClient
from core.validators import PreValidator, PostValidator
from core.prefetcher import PreFetcher
from utils.mock_components import MockSSH, MockRDP

class TestExecutor:
    """Executes test cases following the 4-stage workflow"""
    
    def __init__(self, config: Dict, test_case: Dict):
        self.config = config
        self.test_case = test_case
        self.logger = logging.getLogger(f"{__name__}.{test_case.get('name', 'test')}")
        
        # Initialize API client
        self.api_client = AviAPIClient(
            base_url=config['api']['base_url'],
            username=config['api']['username'],
            password=config['api']['password']
        )
        
        # Initialize components
        self.prefetcher = PreFetcher(self.api_client)
        self.pre_validator = PreValidator(self.api_client)
        self.post_validator = PostValidator(self.api_client)
        
        # Mock components
        self.mock_ssh = MockSSH()
        self.mock_rdp = MockRDP()
    
    def run(self) -> Dict:
        """Execute the complete test workflow"""
        test_name = self.test_case.get('name', 'Unknown')
        self.logger.info(f"=" * 60)
        self.logger.info(f"Executing Test Case: {test_name}")
        self.logger.info(f"=" * 60)
        
        try:
            # Authenticate
            self.logger.info("Stage 0: Authentication")
            self.api_client.authenticate()
            self.logger.info("[OK] Authentication successful")
            
            # Stage 1: Pre-Fetcher
            self.logger.info("\nStage 1: Pre-Fetcher")
            prefetch_result = self._run_prefetcher()
            self.logger.info("[OK] Pre-fetch completed")
            
            # Stage 2: Pre-Validation
            self.logger.info("\nStage 2: Pre-Validation")
            vs_uuid = self._run_pre_validation()
            self.logger.info(f"[OK] Pre-validation passed (UUID: {vs_uuid})")
            
            # Stage 3: Task/Trigger
            self.logger.info("\nStage 3: Task/Trigger")
            trigger_result = self._run_trigger(vs_uuid)
            self.logger.info("[OK] Trigger executed successfully")
            
            # Stage 4: Post-Validation (if configured)
            if self.test_case.get('stages', {}).get('post_validation', {}).get('enabled', True):
                self.logger.info("\nStage 4: Post-Validation")
                self._run_post_validation(vs_uuid)
                self.logger.info("[OK] Post-validation passed")
            
            # Execute mock components if specified
            self._execute_mock_components()
            
            self.logger.info(f"\n{'=' * 60}")
            self.logger.info(f"Test Case '{test_name}': PASSED")
            self.logger.info(f"{'=' * 60}\n")
            
            return {
                'test_case': test_name,
                'status': 'PASSED',
                'prefetch_data': prefetch_result,
                'vs_uuid': vs_uuid
            }
            
        except Exception as e:
            self.logger.error(f"\n{'=' * 60}")
            self.logger.error(f"Test Case '{test_name}': FAILED")
            self.logger.error(f"Error: {str(e)}")
            self.logger.error(f"{'=' * 60}\n")
            raise
    
    def _run_prefetcher(self) -> Dict:
        """Execute pre-fetcher stage"""
        result = {}
        
        # Fetch tenants
        if self.test_case.get('stages', {}).get('prefetch', {}).get('fetch_tenants', True):
            tenants = self.prefetcher.fetch_tenants()
            result['tenants'] = tenants
            self.logger.info(f"  - Fetched {len(tenants)} tenant(s)")
        
        # Fetch virtual services
        if self.test_case.get('stages', {}).get('prefetch', {}).get('fetch_virtual_services', True):
            virtual_services = self.prefetcher.fetch_virtual_services()
            result['virtual_services'] = virtual_services
            self.logger.info(f"  - Fetched {len(virtual_services)} virtual service(s)")
        
        # Fetch service engines
        if self.test_case.get('stages', {}).get('prefetch', {}).get('fetch_service_engines', True):
            service_engines = self.prefetcher.fetch_service_engines()
            result['service_engines'] = service_engines
            self.logger.info(f"  - Fetched {len(service_engines)} service engine(s)")
        
        return result
    
    def _run_pre_validation(self) -> str:
        """Execute pre-validation stage"""
        target_vs_name = self.test_case.get('target', {}).get('virtual_service_name')
        
        if not target_vs_name:
            raise ValueError("Target virtual service name not specified in test case")
        
        self.logger.info(f"  - Looking for Virtual Service: {target_vs_name}")
        
        # Find and validate the virtual service
        vs_uuid = self.pre_validator.find_virtual_service_by_name(target_vs_name)
        self.logger.info(f"  - Found Virtual Service UUID: {vs_uuid}")
        
        # Validate that it's enabled
        is_enabled = self.pre_validator.validate_vs_enabled(vs_uuid)
        
        if not is_enabled:
            raise AssertionError(f"Virtual Service '{target_vs_name}' is not enabled")
        
        self.logger.info(f"  - Virtual Service is enabled: True")
        
        return vs_uuid
    
    def _run_trigger(self, vs_uuid: str) -> Dict:
        """Execute task/trigger stage"""
        action = self.test_case.get('trigger', {}).get('action', 'disable')
        
        if action == 'disable':
            self.logger.info(f"  - Disabling Virtual Service (UUID: {vs_uuid})")
            result = self.api_client.update_virtual_service(vs_uuid, {'enabled': False})
            self.logger.info(f"  - Virtual Service disabled successfully")
            return result
        elif action == 'enable':
            self.logger.info(f"  - Enabling Virtual Service (UUID: {vs_uuid})")
            result = self.api_client.update_virtual_service(vs_uuid, {'enabled': True})
            self.logger.info(f"  - Virtual Service enabled successfully")
            return result
        else:
            raise ValueError(f"Unknown trigger action: {action}")
    
    def _run_post_validation(self, vs_uuid: str):
        """Execute post-validation stage"""
        expected_state = self.test_case.get('trigger', {}).get('action', 'disable') == 'disable'
        expected_enabled = not expected_state
        
        self.logger.info(f"  - Validating Virtual Service state (UUID: {vs_uuid})")
        
        is_valid = self.post_validator.validate_vs_state(vs_uuid, expected_enabled)
        
        if not is_valid:
            raise AssertionError(
                f"Post-validation failed: Virtual Service enabled state is not {expected_enabled}"
            )
        
        self.logger.info(f"  - Virtual Service enabled state: {expected_enabled} [OK]")
    
    def _execute_mock_components(self):
        """Execute mock SSH/RDP components if configured"""
        mock_components = self.test_case.get('mock_components', {})
        
        if mock_components.get('ssh', {}).get('enabled', False):
            ssh_config = mock_components['ssh']
            host = ssh_config.get('host', 'unknown')
            self.logger.info(f"\nExecuting Mock SSH Component:")
            self.mock_ssh.connect(host)
            
            for command in ssh_config.get('commands', []):
                self.mock_ssh.execute(command)
            
            self.mock_ssh.disconnect()
        
        if mock_components.get('rdp', {}).get('enabled', False):
            rdp_config = mock_components['rdp']
            host = rdp_config.get('host', 'unknown')
            self.logger.info(f"\nExecuting Mock RDP Component:")
            self.mock_rdp.connect(host)
            self.mock_rdp.validate()
            self.mock_rdp.disconnect()