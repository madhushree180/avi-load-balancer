# VMware Avi Load Balancer Test Automation Framework

A professional-grade, configuration-driven Python test automation framework for testing VMware Avi Load Balancer APIs with parallel execution, comprehensive validation, and mock component support.

## 🎯 Overview

This framework is designed to automate testing of VMware Avi Load Balancer through a modular, 4-stage workflow:

1. **Pre-Fetcher**: Retrieves all tenants, virtual services, and service engines
2. **Pre-Validation**: Validates the target resource meets preconditions
3. **Task/Trigger**: Executes the main API operation
4. **Post-Validation**: Verifies the operation completed successfully

## ✨ Key Features

- **Configuration-Driven Design**: Define all test cases, API endpoints, and credentials in YAML
- **Parallel Execution**: Run multiple test cases simultaneously using ThreadPoolExecutor
- **4-Stage Workflow**: Comprehensive test execution pipeline with logging at each stage
- **Mock Components**: Stubbed SSH and RDP implementations for network operations
- **Modular Architecture**: Clean separation of concerns with dedicated modules for API, validation, execution
- **Comprehensive Logging**: Detailed logs to both console and file with configurable levels
- **Error Handling**: Robust exception handling with detailed error messages

## 📁 Project Structure

```
avi-test-framework/
├── main.py                      # Entry point - orchestrates test execution
├── core/
│   ├── __init__.py
│   ├── api_client.py           # AviAPIClient - Handles all API interactions and auth
│   ├── test_executor.py        # TestExecutor - Executes 4-stage test workflow
│   ├── validators.py           # PreValidator, PostValidator - Validation logic
│   ├── prefetcher.py           # PreFetcher - Retrieves API data before tests
│   ├── logger.py               # Logging configuration and setup
│   └── __pycache__/
├── utils/
│   ├── __init__.py
│   ├── mock_components.py      # MockSSH, MockRDP - Stubbed implementations
│   └── __pycache__/
├── config/
│   ├── config.yaml             # Main configuration (API, execution, logging)
│   └── test_cases.yaml         # Test case definitions with stages and actions
├── logs/                        # Execution logs (auto-created)
├── frontend/                    # Web UI (React + Vite)
│   ├── src/
│   ├── public/
│   ├── package.json
│   └── vite.config.js
├── requirements.txt            # Python dependencies
├── README.md                    # This file
└── fix_unicode.py             # Utility script
```

## 🔧 Installation & Setup

### Prerequisites

- Python 3.8 or higher
- pip package manager
- Git Bash (recommended for Windows users)

### Step 1: Install Python Dependencies

```bash
cd avi-test-framework
pip install -r requirements.txt
```

### Step 2: Configure Credentials

Edit `config/config.yaml` and update with your credentials:

```yaml
api:
  base_url: "https://semantic-brandea-banao-dc049ed0.koyeb.app"
  username: "your_username"      # Change this
  password: "your_password"      # Change this
```

### Step 3: Create User Account (if needed)

Register a new user via Postman or curl:

```bash
curl -X POST https://semantic-brandea-banao-dc049ed0.koyeb.app/register \
  -H "Content-Type: application/json" \
  -d '{
    "username": "your_username",
    "password": "your_strong_password"
  }'
```

## 📋 Configuration

### config.yaml

Main configuration file with API settings and execution parameters:

```yaml
# Avi Load Balancer Test Framework Configuration

api:
  base_url: "https://semantic-brandea-banao-dc049ed0.koyeb.app"
  username: "test_user_001"
  password: "SecurePass123!"

execution:
  max_parallel_workers: 2       # Number of concurrent test cases
  timeout_seconds: 300          # Request timeout

logging:
  level: "INFO"                 # DEBUG, INFO, WARNING, ERROR
  log_to_file: true
  log_directory: "logs"
```

### test_cases.yaml

Define test cases with 4-stage workflow configuration:

```yaml
test_cases:
  - name: "TC001_Disable_BackendVS_T1R_1000_1"
    description: "Disable virtual service and validate"
    
    target:
      virtual_service_name: "backend-vs-t1r_1000-1"
    
    stages:
      prefetch:
        fetch_tenants: true
        fetch_virtual_services: true
        fetch_service_engines: true
      
      pre_validation:
        enabled: true
        validate_enabled: true
      
      trigger:
        action: "disable"        # Options: disable, enable
      
      post_validation:
        enabled: true
        validate_state: true
    
    mock_components:
      ssh:
        enabled: true
        host: "10.10.10.100"
        port: 22
        commands:
          - "systemctl status avi-controller"
          - "cat /var/log/avi/virtualservice.log"
      
      rdp:
        enabled: false
        host: "10.10.10.101"
        port: 3389
```

## 🚀 Running Tests

### Basic Execution

```bash
python main.py
```

### Custom Configuration

```bash
python main.py \
  --config config/config.yaml \
  --test-cases config/test_cases.yaml \
  --parallel 2 \
  --log-level DEBUG
```

### Available Options

```
--config PATH              Path to config file (default: config/config.yaml)
--test-cases PATH         Path to test cases file (default: config/test_cases.yaml)
--parallel N              Number of parallel workers (default: 2)
--log-level LEVEL         Logging level: DEBUG, INFO, WARNING, ERROR (default: INFO)
```

## 🔄 4-Stage Workflow

### Stage 1: Pre-Fetcher
- Retrieves all tenants from the API
- Fetches all virtual services
- Fetches all service engines
- Logs counts and names for verification

```python
# Fetches data to establish baseline
tenants = api_client.get_tenants()
virtual_services = api_client.get_virtual_services()
service_engines = api_client.get_service_engines()
```

### Stage 2: Pre-Validation
- Locates the target virtual service by name
- Verifies the resource exists and is in the expected state
- Raises exceptions if preconditions aren't met

```python
# Example: Find and validate Virtual Service named "backend-vs-t1r_1000-1"
vs_uuid = validator.find_virtual_service_by_name("backend-vs-t1r_1000-1")
is_enabled = validator.validate_vs_enabled(vs_uuid)  # Must be True
```

### Stage 3: Task/Trigger
- Executes the main API operation using the UUID
- Sends the configured payload (e.g., {"enabled": false})
- Handles both enable and disable operations

```python
# PUT request to disable virtual service
result = api_client.update_virtual_service(vs_uuid, {'enabled': False})
```

### Stage 4: Post-Validation
- Verifies the operation completed successfully
- Fetches the resource again and validates state change
- Confirms enabled state matches expected value

```python
# Verify the service is now disabled
is_valid = validator.validate_vs_state(vs_uuid, expected_enabled=False)
```

## 🔐 Authentication Flow

The framework handles authentication automatically:

### Step 1: Register User
```
POST /register
Body: {"username": "user", "password": "pass"}
```

### Step 2: Login
```
POST /login
Auth: Basic Auth (username:password)
Response: {"token": "abc123..."}
```

### Step 3: API Calls
```
GET /api/virtualservice
Header: Authorization: Bearer <token>
```

All authentication is handled in `core/api_client.py::authenticate()`.

## 📊 API Endpoints

### Virtual Services

```
GET    /api/virtualservice           - List all virtual services
GET    /api/virtualservice/{uuid}    - Get specific VS
PUT    /api/virtualservice/{uuid}    - Update VS (disable/enable)
```

### Tenants

```
GET    /api/tenant                   - List all tenants
```

### Service Engines

```
GET    /api/serviceengine            - List all service engines
```

## 🧩 Mock Components

The framework includes stubbed SSH and RDP implementations for testing without actual connections:

### Mock SSH

```python
from utils.mock_components import MockSSH

ssh = MockSSH()
ssh.connect("10.10.10.100", port=22)
output = ssh.execute("systemctl status avi-controller")
ssh.disconnect()

# Output:
# MOCK_SSH: Connecting to host 10.10.10.100:22...
# MOCK_SSH: Successfully connected to 10.10.10.100
# MOCK_SSH: Executing command: systemctl status avi-controller
# MOCK_SSH: Command 'systemctl status avi-controller' executed successfully
```

### Mock RDP

```python
from utils.mock_components import MockRDP

rdp = MockRDP()
rdp.connect("10.10.10.102", port=3389)
rdp.validate()
rdp.disconnect()

# Output:
# MOCK_RDP: Initiating RDP connection to 10.10.10.102:3389...
# MOCK_RDP: RDP session established with 10.10.10.102
# MOCK_RDP: Validating remote connection...
# MOCK_RDP: Remote connection validated successfully
```

## 📝 Logging

Logs are written to both console and file:

### Console Output
```
Simple format showing timestamp and message level
Example: "2024-01-19 14:23:45 - INFO - Test case 'TC001' started"
```

### File Logs
```
Location: logs/test_execution.log
Format: Detailed with module names and timestamps
```

### Log Levels

- **DEBUG**: Detailed information for debugging (API calls, method traces)
- **INFO**: General information about test execution (stages, results)
- **WARNING**: Warning messages for non-critical issues
- **ERROR**: Error messages for failures and exceptions

## 🔀 Parallel Execution

Tests are executed in parallel using Python's `ThreadPoolExecutor`:

```python
# From main.py
with ThreadPoolExecutor(max_workers=2) as executor:
    future_to_test = {
        executor.submit(execute_test_case, tc, config): tc 
        for tc in test_cases
    }
    
    for future in as_completed(future_to_test):
        result = future.result()
```

Multiple test cases run concurrently based on `max_parallel_workers` setting.

## 📊 Test Results

After execution, you'll see a summary like:

```
============================================================
TEST EXECUTION SUMMARY
============================================================
Total Tests: 2
Passed: 2
Failed: 0
Errors: 0
============================================================
[PASS] TC001_Disable_BackendVS_T1R_1000_1: PASSED
[PASS] TC002_Validate_Another_VS: PASSED
============================================================
```

## 🐛 Troubleshooting

### Authentication Fails
- Verify credentials in `config/config.yaml`
- Check if user is registered: `POST /register`
- Ensure password is correct

### Virtual Service Not Found
- Verify the virtual service name in `test_cases.yaml`
- Check what virtual services exist: Use pre-fetch logging

### API Connection Issues
- Verify base_url is correct and accessible
- Check network connectivity
- Look at detailed logs with `--log-level DEBUG`

### Tests Hang
- Increase timeout_seconds in `config.yaml`
- Check if API server is responding
- Look for network timeouts in logs

## 📦 Required Packages

```
requests==2.31.0              # HTTP requests
PyYAML==6.0.1                 # YAML parsing
pytest==7.4.3                 # Testing framework
python-dotenv==1.0.0          # Environment variables
```

Install all with: `pip install -r requirements.txt`

## 🎓 Understanding the Code

### api_client.py
- `AviAPIClient`: Main API interaction class
- `authenticate()`: Handles registration and login
- `get_tenants()`, `get_virtual_services()`: Fetch data
- `update_virtual_service()`: Modify virtual services

### test_executor.py
- `TestExecutor`: Orchestrates 4-stage workflow
- `_run_prefetcher()`: Stage 1 - fetch data
- `_run_pre_validation()`: Stage 2 - validate preconditions
- `_run_trigger()`: Stage 3 - execute operation
- `_run_post_validation()`: Stage 4 - verify results

### validators.py
- `PreValidator`: Checks preconditions (resource exists, enabled state)
- `PostValidator`: Verifies results after operation

### prefetcher.py
- `PreFetcher`: Fetches tenants, VirtualServices, ServiceEngines, Pools

### mock_components.py
- `MockSSH`: Simulated SSH operations
- `MockRDP`: Simulated RDP operations

## 🔗 API Documentation

For complete Avi Load Balancer API documentation:
https://devel1noper.broadcom.com/xapis/vmware-avi-load-balancer/latest/

## 📚 VMware Avi Concepts

### Virtual Services (VS)
- Public-facing endpoint that receives client traffic
- Can be enabled/disabled
- Associated with pools of backend servers

### Service Engines (SE)
- Distribute traffic to backend servers
- Run the actual load balancing logic

### Pools
- Collections of backend servers
- Referenced by virtual services

### Tenants
- Logical isolation/compartmentalization
- Multi-tenancy support

### Learning Resources
- Core Concepts: https://www.youtube.com/playlist?list=PLVWhE5A1gLY6Y3qhuRFo7rEpPMdjsO6Q1

## 📄 License

This framework is provided as-is for testing VMware Avi Load Balancer.

## 👤 Support

For issues or questions, refer to:
1. Logs in `logs/test_execution.log`
2. Run with `--log-level DEBUG` for detailed information
3. Check API documentation
4. Verify configuration files

---

**Last Updated**: January 2024
**Version**: 1.0
**Framework**: Python 3.8+
