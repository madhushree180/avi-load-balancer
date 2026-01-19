"""
Mock Components - Stubbed SSH and RDP implementations
"""

import logging
import time

class MockSSH:
    """Mock SSH client for demonstration purposes"""
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self.connected = False
        self.host = None
    
    def connect(self, host: str, port: int = 22, username: str = None):
        """Mock SSH connection"""
        self.host = host
        print(f"MOCK_SSH: Connecting to host {host}:{port}...")
        self.logger.info(f"MOCK_SSH: Establishing SSH connection to {host}:{port}")
        time.sleep(0.1)  # Simulate connection delay
        self.connected = True
        print(f"MOCK_SSH: Successfully connected to {host}")
        self.logger.info(f"MOCK_SSH: Connection established")
    
    def execute(self, command: str) -> str:
        """Mock SSH command execution"""
        if not self.connected:
            raise Exception("MOCK_SSH: Not connected")
        
        print(f"MOCK_SSH: Executing command: {command}")
        self.logger.info(f"MOCK_SSH: Running command: {command}")
        time.sleep(0.05)  # Simulate execution time
        
        mock_output = f"MOCK_OUTPUT: Command '{command}' executed successfully"
        print(f"MOCK_SSH: {mock_output}")
        
        return mock_output
    
    def disconnect(self):
        """Mock SSH disconnection"""
        if self.connected:
            print(f"MOCK_SSH: Disconnecting from {self.host}...")
            self.logger.info(f"MOCK_SSH: Closing connection to {self.host}")
            self.connected = False
            print("MOCK_SSH: Connection closed")


class MockRDP:
    """Mock RDP client for demonstration purposes"""
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self.connected = False
        self.host = None
    
    def connect(self, host: str, port: int = 3389, username: str = None):
        """Mock RDP connection"""
        self.host = host
        print(f"MOCK_RDP: Initiating RDP connection to {host}:{port}...")
        self.logger.info(f"MOCK_RDP: Connecting to remote desktop {host}:{port}")
        time.sleep(0.15)  # Simulate connection delay
        self.connected = True
        print(f"MOCK_RDP: RDP session established with {host}")
        self.logger.info(f"MOCK_RDP: Remote desktop connection active")
    
    def validate(self) -> bool:
        """Mock RDP connection validation"""
        if not self.connected:
            raise Exception("MOCK_RDP: Not connected")
        
        print("MOCK_RDP: Validating remote connection...")
        self.logger.info("MOCK_RDP: Performing connection validation")
        time.sleep(0.05)
        print("MOCK_RDP: Remote connection validated successfully")
        self.logger.info("MOCK_RDP: Validation complete - connection is healthy")
        
        return True
    
    def execute_remote_command(self, command: str):
        """Mock remote command execution"""
        if not self.connected:
            raise Exception("MOCK_RDP: Not connected")
        
        print(f"MOCK_RDP: Executing remote command: {command}")
        self.logger.info(f"MOCK_RDP: Running remote command: {command}")
        time.sleep(0.05)
        print(f"MOCK_RDP: Command completed successfully")
    
    def disconnect(self):
        """Mock RDP disconnection"""
        if self.connected:
            print(f"MOCK_RDP: Terminating RDP session with {self.host}...")
            self.logger.info(f"MOCK_RDP: Closing remote desktop connection to {self.host}")
            self.connected = False
            print("MOCK_RDP: RDP session terminated")