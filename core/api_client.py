"""
Avi API Client - Handles all API interactions
"""

import requests
import logging
from typing import Dict, List, Optional
from requests.auth import HTTPBasicAuth

class AviAPIClient:
    """Client for interacting with Avi Load Balancer API"""
    
    def __init__(self, base_url: str, username: str, password: str):
        self.base_url = base_url.rstrip('/')
        self.username = username
        self.password = password
        self.token: Optional[str] = None
        self.session = requests.Session()
        self.logger = logging.getLogger(__name__)
    
    def authenticate(self) -> str:
        """Authenticate and obtain bearer token"""
        self.logger.info("Authenticating with Avi API...")
        
        # Step 1: Register (will fail if already registered, which is fine)
        try:
            register_url = f"{self.base_url}/register"
            register_payload = {
                "username": self.username,
                "password": self.password
            }
            
            response = self.session.post(register_url, json=register_payload)
            
            if response.status_code == 201:
                self.logger.info("User registered successfully")
            elif response.status_code == 400:
                self.logger.debug("User already registered (expected)")
            else:
                self.logger.warning(f"Registration response: {response.status_code}")
        except Exception as e:
            self.logger.debug(f"Registration skipped or failed: {e}")
        
        # Step 2: Login to get token
        login_url = f"{self.base_url}/login"
        
        response = self.session.post(
            login_url,
            auth=HTTPBasicAuth(self.username, self.password)
        )
        
        if response.status_code != 200:
            raise Exception(f"Authentication failed: {response.status_code} - {response.text}")
        
        data = response.json()
        self.token = data.get('token')
        
        if not self.token:
            raise Exception("No token received from authentication")
        
        # Set authorization header for future requests
        self.session.headers.update({
            'Authorization': f'Bearer {self.token}',
            'Content-Type': 'application/json'
        })
        
        self.logger.info("Authentication successful")
        return self.token
    
    def _make_request(self, method: str, endpoint: str, **kwargs) -> requests.Response:
        """Make an authenticated API request"""
        if not self.token:
            raise Exception("Not authenticated. Call authenticate() first.")
        
        url = f"{self.base_url}{endpoint}"
        
        self.logger.debug(f"{method} {url}")
        
        response = self.session.request(method, url, **kwargs)
        
        self.logger.debug(f"Response: {response.status_code}")
        
        if response.status_code >= 400:
            self.logger.error(f"API Error: {response.status_code} - {response.text}")
            response.raise_for_status()
        
        return response
    
    def get_tenants(self) -> List[Dict]:
        """Fetch all tenants"""
        response = self._make_request('GET', '/api/tenant')
        return response.json().get('results', [])
    
    def get_virtual_services(self, tenant: str = 'admin') -> List[Dict]:
        """Fetch all virtual services"""
        response = self._make_request('GET', f'/api/virtualservice')
        return response.json().get('results', [])
    
    def get_virtual_service(self, uuid: str) -> Dict:
        """Fetch a specific virtual service by UUID"""
        response = self._make_request('GET', f'/api/virtualservice/{uuid}')
        return response.json()
    
    def update_virtual_service(self, uuid: str, data: Dict) -> Dict:
        """Update a virtual service"""
        response = self._make_request('PUT', f'/api/virtualservice/{uuid}', json=data)
        return response.json()
    
    def get_service_engines(self) -> List[Dict]:
        """Fetch all service engines"""
        response = self._make_request('GET', '/api/serviceengine')
        return response.json().get('results', [])
    
    def get_pools(self) -> List[Dict]:
        """Fetch all pools"""
        response = self._make_request('GET', '/api/pool')
        return response.json().get('results', [])