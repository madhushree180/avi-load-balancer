# VMware Avi Load Balancer Test Automation Framework

A professional Python test automation framework for VMware Avi Load Balancer with 4-stage workflow, parallel execution, and mock components.

## 📋 Quick Start

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Configure Credentials
Edit `config/config.yaml`:
```yaml
api:
  base_url: "https://semantic-brandea-banao-dc049ed0.koyeb.app"
  username: "your_username"
  password: "your_password"
```

### 3. Register User (if new)
```bash
curl -X POST https://semantic-brandea-banao-dc049ed0.koyeb.app/register \
  -H "Content-Type: application/json" \
  -d '{"username": "your_username", "password": "your_password"}'
```

### 4. Run Tests
```bash
python main.py
```

## 🎯 Features

- ✅ **4-Stage Workflow**: Pre-Fetcher → Pre-Validation → Task/Trigger → Post-Validation
- ✅ **Configuration-Driven**: All settings in YAML
- ✅ **Parallel Execution**: Run multiple tests concurrently
- ✅ **Mock Components**: Stubbed SSH/RDP for testing
- ✅ **Comprehensive Logging**: Console and file logs
- ✅ **Error Handling**: Detailed exception reporting

## 📁 Project Structure

```
avi-test-framework/
├── main.py                      # Entry point
├── core/
│   ├── api_client.py           # API interactions
│   ├── test_executor.py        # Test execution engine
│   ├── validators.py           # Pre/Post validators
│   ├── prefetcher.py           # Data retrieval
│   └── logger.py               # Logging setup
├── utils/
│   └── mock_components.py      # Mock SSH/RDP
├── config/
│   ├── config.yaml             # Configuration
│   └── test_cases.yaml         # Test definitions
├── logs/                        # Log files (auto-created)
├── frontend/                    # React web UI
└── requirements.txt
```

## 🔄 4-Stage Workflow

### Stage 1: Pre-Fetcher
Retrieves tenants, virtual services, and service engines from API

### Stage 2: Pre-Validation
Validates target resource exists and meets preconditions (e.g., enabled=true)

### Stage 3: Task/Trigger
Executes main operation (PUT request with {"enabled": false} to disable VS)

### Stage 4: Post-Validation
Verifies operation completed successfully (GET and check enabled state)

## 🚀 Usage Examples

### Run All Tests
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
--config PATH           Path to config file (default: config/config.yaml)
--test-cases PATH       Path to test cases file (default: config/test_cases.yaml)
--parallel N            Number of parallel workers (default: 2)
--log-level LEVEL       Logging level: DEBUG, INFO, WARNING, ERROR
```

## 📊 Example Test Case

```yaml
test_cases:
  - name: "TC001_Disable_BackendVS_T1R_1000_1"
    description: "Disable virtual service backend-vs-t1r_1000-1"
    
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
        action: "disable"
      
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
      
      rdp:
        enabled: false
        host: "10.10.10.101"
```

## 🔐 Authentication

The framework handles authentication automatically:

1. **Register** → POST `/register` with username/password
2. **Login** → POST `/login` with Basic Auth (username:password)
3. **Get Token** → Response contains Bearer token
4. **API Calls** → Use `Authorization: Bearer <token>` header

## 🧩 Mock Components

### SSH Example
```python
from utils.mock_components import MockSSH

ssh = MockSSH()
ssh.connect("10.10.10.100")
ssh.execute("systemctl status avi-controller")
ssh.disconnect()
```

### RDP Example
```python
from utils.mock_components import MockRDP

rdp = MockRDP()
rdp.connect("10.10.10.102")
rdp.validate()
rdp.disconnect()
```

## 📊 Test Results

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

## 📝 Logging

- **Console**: Simple format with timestamp and level
- **File**: `logs/test_execution.log` with detailed information
- **Levels**: DEBUG, INFO, WARNING, ERROR

## 🔗 API Endpoints

```
GET    /api/virtualservice           List all virtual services
GET    /api/virtualservice/{uuid}    Get specific VS
PUT    /api/virtualservice/{uuid}    Update VS (enable/disable)
GET    /api/tenant                   List all tenants
GET    /api/serviceengine            List all service engines
```

## 📦 Dependencies

```
requests==2.31.0              # HTTP requests
PyYAML==6.0.1                 # YAML configuration
pytest==7.4.3                 # Testing framework
```

## 🐛 Troubleshooting

| Issue | Solution |
|-------|----------|
| Authentication fails | Check credentials in config.yaml, register user if needed |
| Virtual Service not found | Verify name in test_cases.yaml, check available VSes |
| API connection error | Verify base_url, check network connectivity |
| Tests timeout | Increase timeout_seconds in config.yaml |
| Detailed errors | Run with `--log-level DEBUG` |

## 📚 Resources

- **API Documentation**: https://devel1noper.broadcom.com/xapis/vmware-avi-load-balancer/latest/
- **Learning**: https://www.youtube.com/playlist?list=PLVWhE5A1gLY6Y3qhuRFo7rEpPMdjsO6Q1

## 📄 Configuration Files

### config.yaml
```yaml
api:
  base_url: "https://semantic-brandea-banao-dc049ed0.koyeb.app"
  username: "test_user_001"
  password: "SecurePass123!"

execution:
  max_parallel_workers: 2
  timeout_seconds: 300

logging:
  level: "INFO"
  log_to_file: true
  log_directory: "logs"
```

## ✨ Key Components

- **api_client.py**: Handles authentication and API interactions
- **test_executor.py**: Orchestrates 4-stage test workflow
- **validators.py**: Pre and post-validation logic
- **prefetcher.py**: Fetches data from API
- **mock_components.py**: Stubbed SSH/RDP implementations
- **logger.py**: Centralized logging setup

---

**Version**: 1.0  
**Python**: 3.8+  
**Last Updated**: January 2024

3. **Configure credentials**

Edit `config/config.yaml` and update your credentials:
```yaml
api:
  base_url: "https://semantic-brandea-banao-dc049ed0.koyeb.app"
  username: "your_username"      # Change this
  password: "your_password"      # Change this
```

### First-Time Setup

Before running tests, you need to register your account with the mock API:

The framework will automatically attempt registration during authentication. If you want to register manually:

```bash
curl -X POST https://semantic-brandea-banao-dc049ed0.koyeb.app/register \
  -H "Content-Type: application/json" \
  -d '{"username": "your_username", "password": "your_password"}'
```

### Running Tests

**Run all test cases with default settings:**
```bash
python main.py
```

**Run with custom configuration:**
```bash
python main.py --config config/config.yaml --test-cases config/test_cases.yaml
```

**Adjust parallel workers:**
```bash
python main.py --parallel 4
```

**Enable debug logging:**
```bash
python main.py --log-level DEBUG
```

**Show all options:**
```bash
python main.py --help
```

## 📝 Configuration Guide

### Main Configuration (config/config.yaml)

```yaml
api:
  base_url: "https://semantic-brandea-banao-dc049ed0.koyeb.app"
  username: "test_user_001"
  password: "SecurePass123!"

execution:
  max_parallel_workers: 2
  timeout_seconds: 300

logging:
  level: "INFO"
  log_to_file: true
  log_directory: "logs"
```

### Test Cases (config/test_cases.yaml)

Each test case supports the following structure:

```yaml
test_cases:
  - name: "TC001_Example_Test"
    description: "Description of what this test does"
    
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
        action: "disable"  # Options: disable, enable
      
      post_validation:
        enabled: true
        validate_state: true
    
    mock_components:
      ssh:
        enabled: true
        host: "10.10.10.100"
        commands:
          - "systemctl status avi-controller"
      
      rdp:
        enabled: false
        host: "10.10.10.101"
```

## 🔄 Execution Workflow

### Stage 0: Authentication
- Register user (if not exists)
- Login with Basic Auth
- Obtain Bearer token
- Set Authorization header

### Stage 1: Pre-Fetcher
- Fetch all tenants
- Fetch all virtual services
- Fetch all service engines
- Log counts and names

### Stage 2: Pre-Validation
- Find Virtual Service by name
- Extract UUID from results
- Validate that VS is enabled (`"enabled": true`)

### Stage 3: Task/Trigger
- Convert GET endpoint to PUT using UUID
- Send payload to modify VS state
- Action examples: disable (`{"enabled": false}`)

### Stage 4: Post-Validation
- Fetch VS again using UUID
- Validate state matches expected
- Confirm operation success

### Mock Components (Optional)
- Execute mock SSH commands
- Perform mock RDP validations

## 🧪 Test Case Examples

### Example 1: Disable Virtual Service
```yaml
- name: "Disable_VirtualService"
  target:
    virtual_service_name: "backend-vs-t1r_1000-1"
  trigger:
    action: "disable"
```

### Example 2: Enable Virtual Service with SSH
```yaml
- name: "Enable_VirtualService_With_SSH"
  target:
    virtual_service_name: "backend-vs-t1r_1000-1"
  trigger:
    action: "enable"
  mock_components:
    ssh:
      enabled: true
      host: "10.10.10.100"
      commands:
        - "tail -f /var/log/avi/virtualservice.log"
```

## 📊 Sample Output

```
2025-01-18 15:30:45 - INFO - Avi Load Balancer Test Automation Framework
2025-01-18 15:30:45 - INFO - ============================================================
2025-01-18 15:30:45 - INFO - Loaded 2 test case(s)
2025-01-18 15:30:45 - INFO - Executing 2 test cases in parallel (max workers: 2)
2025-01-18 15:30:45 - INFO - Starting test case: TC001_Disable_BackendVS_T1R_1000_1
2025-01-18 15:30:45 - INFO - Starting test case: TC002_Validate_Another_VS
2025-01-18 15:30:46 - INFO - ============================================================
2025-01-18 15:30:46 - INFO - Executing Test Case: TC001_Disable_BackendVS_T1R_1000_1
2025-01-18 15:30:46 - INFO - ============================================================
2025-01-18 15:30:46 - INFO - Stage 0: Authentication
2025-01-18 15:30:47 - INFO - ✓ Authentication successful
2025-01-18 15:30:47 - INFO - Stage 1: Pre-Fetcher
2025-01-18 15:30:48 - INFO -   - Fetched 2 tenant(s)
2025-01-18 15:30:48 - INFO -   - Fetched 5 virtual service(s)
2025-01-18 15:30:49 - INFO -   - Fetched 3 service engine(s)
2025-01-18 15:30:49 - INFO - ✓ Pre-fetch completed
...
2025-01-18 15:30:55 - INFO - ============================================================
2025-01-18 15:30:55 - INFO - TEST EXECUTION SUMMARY
2025-01-18 15:30:55 - INFO - ============================================================
2025-01-18 15:30:55 - INFO - Total Tests: 2
2025-01-18 15:30:55 - INFO - Passed: 2
2025-01-18 15:30:55 - INFO - Failed: 0
2025-01-18 15:30:55 - INFO - Errors: 0
2025-01-18 15:30:55 - INFO - ============================================================
2025-01-18 15:30:55 - INFO - ✓ TC001_Disable_BackendVS_T1R_1000_1: PASSED
2025-01-18 15:30:55 - INFO - ✓ TC002_Validate_Another_VS: PASSED
```

## 🔍 API Endpoints Reference

| Endpoint | Method | Purpose |
|----------|--------|---------|
| `/register` | POST | Register new user |
| `/login1` | POST | Login with Basic Auth |
| `/api/tenant` | GET | List all tenants |
| `/api/virtualservice` | GET | List all virtual services |
| `/api/virtualservice/{uuid}` | GET | Get specific VS |
| `/api/virtualservice/{uuid}` | PUT | Update VS state |
| `/api/serviceengine` | GET | List service engines |

## 🛠️ Extending the Framework

### Adding New Test Cases

1. Edit `config/test_cases.yaml`
2. Add new test case with required structure
3. Run the framework

### Adding New API Operations

1. Edit `core/api_client.py`
2. Add new method for the API endpoint
3. Update validators or executors as needed

### Custom Validators

1. Edit `core/validators.py`
2. Add validation methods to `PreValidator` or `PostValidator`
3. Call from `test_executor.py`

## 📋 Troubleshooting

### Authentication Failed
- Verify credentials in `config/config.yaml`
- Check if user is registered
- Ensure base_url is correct

### Virtual Service Not Found
- Confirm VS name matches exactly
- Check pre-fetch logs for available VS names
- Verify you're using the correct tenant

### Parallel Execution Issues
- Reduce `--parallel` workers
- Check for API rate limits
- Review logs for conflicts

## 📚 Resources

- [Avi Load Balancer Core Concepts](https://www.youtube.com/playlist?list=PLVWhE5A1gLY6Y3qhuRFo7rEpPMdjsO6Q1)
- [Avi API Documentation](https://developer.broadcom.com/xapis/vmware-avi-load-balancer/latest/)

## 🤝 Contributing

This is a technical assessment framework. For production use:
- Add comprehensive error handling
- Implement retry logic
- Add result reporting (JSON/HTML)
- Create additional validators
- Add database support for results

## 📄 License

This framework is provided as-is for technical assessment purposes.