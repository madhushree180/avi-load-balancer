"""
Validators - Pre and Post validation logic
"""

import logging
from typing import Optional
from core.api_client import AviAPIClient

class PreValidator:
    """Pre-validation logic for test cases"""
    
    def __init__(self, api_client: AviAPIClient):
        self.api_client = api_client
        self.logger = logging.getLogger(__name__)
    
    def find_virtual_service_by_name(self, name: str) -> str:
        """Find virtual service UUID by name"""
        virtual_services = self.api_client.get_virtual_services()
        
        for vs in virtual_services:
            if vs.get('name') == name:
                # Extract UUID from URL or use uuid field
                uuid = vs.get('uuid') or vs.get('url', '').split('/')[-1]
                return uuid
        
        raise ValueError(f"Virtual Service '{name}' not found")
    
    def validate_vs_enabled(self, uuid: str) -> bool:
        """Validate that a virtual service is enabled"""
        vs = self.api_client.get_virtual_service(uuid)
        
        is_enabled = vs.get('enabled', False)
        
        self.logger.debug(f"Virtual Service {uuid} enabled status: {is_enabled}")
        
        return is_enabled


class PostValidator:
    """Post-validation logic for test cases"""
    
    def __init__(self, api_client: AviAPIClient):
        self.api_client = api_client
        self.logger = logging.getLogger(__name__)
    
    def validate_vs_state(self, uuid: str, expected_enabled: bool) -> bool:
        """Validate virtual service state matches expected"""
        vs = self.api_client.get_virtual_service(uuid)
        
        actual_enabled = vs.get('enabled', False)
        
        self.logger.debug(
            f"Virtual Service {uuid} - Expected: {expected_enabled}, Actual: {actual_enabled}"
        )
        
        return actual_enabled == expected_enabled