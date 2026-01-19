"""
Pre-fetcher - Fetches data from API before test execution
"""

import logging
from typing import List, Dict
from core.api_client import AviAPIClient

class PreFetcher:
    """Handles pre-fetching of data from Avi API"""
    
    def __init__(self, api_client: AviAPIClient):
        self.api_client = api_client
        self.logger = logging.getLogger(__name__)
    
    def fetch_tenants(self) -> List[Dict]:
        """Fetch all tenants"""
        self.logger.debug("Fetching tenants...")
        tenants = self.api_client.get_tenants()
        
        tenant_names = [t.get('name', 'Unknown') for t in tenants]
        self.logger.debug(f"Tenants: {tenant_names}")
        
        return tenants
    
    def fetch_virtual_services(self) -> List[Dict]:
        """Fetch all virtual services"""
        self.logger.debug("Fetching virtual services...")
        virtual_services = self.api_client.get_virtual_services()
        
        vs_names = [vs.get('name', 'Unknown') for vs in virtual_services]
        self.logger.debug(f"Virtual Services: {vs_names}")
        
        return virtual_services
    
    def fetch_service_engines(self) -> List[Dict]:
        """Fetch all service engines"""
        self.logger.debug("Fetching service engines...")
        service_engines = self.api_client.get_service_engines()
        
        se_names = [se.get('name', 'Unknown') for se in service_engines]
        self.logger.debug(f"Service Engines: {se_names}")
        
        return service_engines
    
    def fetch_pools(self) -> List[Dict]:
        """Fetch all pools"""
        self.logger.debug("Fetching pools...")
        pools = self.api_client.get_pools()
        
        pool_names = [p.get('name', 'Unknown') for p in pools]
        self.logger.debug(f"Pools: {pool_names}")
        
        return pools