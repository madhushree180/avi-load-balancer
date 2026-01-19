# Test Case Examples & Customization Guide

## Overview

The framework uses YAML to define test cases. Each test case follows the 4-stage workflow and can be customized for different scenarios.

## Basic Test Case Structure

```yaml
test_cases:
  - name: "TEST_NAME"
    description: "What this test does"
    
    target:
      virtual_service_name: "vs-name"
    
    stages:
      prefetch:
        fetch_tenants: true
        fetch_virtual_services: true
        fetch_service_engines: true
      
      pre_validation:
        enabled: true
        validate_enabled: true
      
      trigger:
        action: "disable"  # or "enable"
      
      post_validation:
        enabled: true
        validate_state: true
    
    mock_components:
      ssh:
        enabled: true
        host: "10.10.10.100"
        port: 22
        commands:
          - "command1"
          - "command2"
      
      rdp:
        enabled: false
        host: "10.10.10.101"
        port: 3389
```

## Example 1: Simple Virtual Service Disable

**Objective**: Disable a virtual service and verify it's disabled

```yaml
test_cases:
  - name: "TC001_Disable_VS"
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
        enabled: false
      rdp:
        enabled: false
```

## Example 2: Enable Virtual Service with SSH Validation

**Objective**: Enable a virtual service and verify via SSH

```yaml
test_cases:
  - name: "TC002_Enable_VS_SSH_Check"
    description: "Enable VS and validate via SSH"
    
    target:
      virtual_service_name: "backend-vs-t1r_1000-1"
    
    stages:
      prefetch:
        fetch_tenants: true
        fetch_virtual_services: true
        fetch_service_engines: true
      
      pre_validation:
        enabled: true
        validate_enabled: false  # Don't validate initial state
      
      trigger:
        action: "enable"
      
      post_validation:
        enabled: true
        validate_state: true
    
    mock_components:
      ssh:
        enabled: true
        host: "10.10.10.100"
        port: 22
        commands:
          - "systemctl status avi-virtualservice"
          - "tail -20 /var/log/avi/virtualservice.log"
      rdp:
        enabled: false
```

## Example 3: Parallel Testing - Two Different Services

**Objective**: Test two virtual services in parallel

```yaml
test_cases:
  - name: "TC003_Disable_VS_A"
    description: "Disable first virtual service"
    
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
        enabled: false
      rdp:
        enabled: false

  - name: "TC004_Enable_VS_B"
    description: "Enable different virtual service in parallel"
    
    target:
      virtual_service_name: "backend-vs-t1r_2000-1"  # Different VS
    
    stages:
      prefetch:
        fetch_tenants: true
        fetch_virtual_services: true
        fetch_service_engines: false  # Skip if not needed
      
      pre_validation:
        enabled: true
        validate_enabled: false
      
      trigger:
        action: "enable"
      
      post_validation:
        enabled: true
        validate_state: true
    
    mock_components:
      ssh:
        enabled: false
      rdp:
        enabled: false
```

## Example 4: Full Workflow with RDP

**Objective**: Disable VS and validate via RDP

```yaml
test_cases:
  - name: "TC005_Disable_With_RDP"
    description: "Disable VS and validate using RDP"
    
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
        enabled: true
        host: "10.10.10.101"
        port: 3389
```

## Example 5: Comprehensive Test Suite

**Objective**: Full test suite with multiple scenarios

```yaml
test_cases:
  # Test 1: Disable and verify
  - name: "TC_DISABLE_PRIMARY"
    description: "Disable primary virtual service"
    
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
          - "tail -50 /var/log/avi/event.log"
      rdp:
        enabled: false

  # Test 2: Re-enable and verify
  - name: "TC_ENABLE_PRIMARY"
    description: "Re-enable primary virtual service"
    
    target:
      virtual_service_name: "backend-vs-t1r_1000-1"
    
    stages:
      prefetch:
        fetch_tenants: true
        fetch_virtual_services: true
        fetch_service_engines: false
      
      pre_validation:
        enabled: true
        validate_enabled: false
      
      trigger:
        action: "enable"
      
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

  # Test 3: Test with RDP
  - name: "TC_RDP_VALIDATION"
    description: "Validate using RDP connection"
    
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
        enabled: false  # Skip API validation
    
    mock_components:
      ssh:
        enabled: false
      rdp:
        enabled: true
        host: "10.10.10.102"
        port: 3389
```

## Configuration Options Explained

### Stages Configuration

#### prefetch
```yaml
prefetch:
  fetch_tenants: true              # Fetch and log all tenants
  fetch_virtual_services: true     # Fetch and log all VSes
  fetch_service_engines: true      # Fetch and log all SEs
```

#### pre_validation
```yaml
pre_validation:
  enabled: true                    # Run pre-validation stage
  validate_enabled: true           # Check that VS is enabled before trigger
```

#### trigger
```yaml
trigger:
  action: "disable"                # "disable" or "enable"
```

#### post_validation
```yaml
post_validation:
  enabled: true                    # Run post-validation stage
  validate_state: true             # Verify final state matches expected
```

### Mock Components

#### SSH Configuration
```yaml
ssh:
  enabled: true                    # Enable/disable SSH mock
  host: "10.10.10.100"             # SSH host IP
  port: 22                         # SSH port
  commands:                        # List of commands to execute
    - "systemctl status avi-controller"
    - "cat /var/log/avi/event.log"
```

#### RDP Configuration
```yaml
rdp:
  enabled: true                    # Enable/disable RDP mock
  host: "10.10.10.101"             # RDP host IP
  port: 3389                       # RDP port
```

## Common Patterns

### Pattern 1: Skip Pre-Validation
Use when you don't care about initial state:
```yaml
pre_validation:
  enabled: true
  validate_enabled: false          # Don't validate initial state
```

### Pattern 2: Skip Certain Prefetch Items
Use when collecting data takes time:
```yaml
prefetch:
  fetch_tenants: true
  fetch_virtual_services: true
  fetch_service_engines: false     # Skip if not needed
```

### Pattern 3: No Post-Validation
Use when you only care about operation success:
```yaml
post_validation:
  enabled: false                   # Skip post-validation
```

### Pattern 4: SSH Only
Use for infrastructure validation:
```yaml
mock_components:
  ssh:
    enabled: true
    host: "10.10.10.100"
    port: 22
    commands:
      - "systemctl status avi-controller"
  rdp:
    enabled: false                 # Disable RDP
```

### Pattern 5: RDP Only
Use for Windows-based validation:
```yaml
mock_components:
  ssh:
    enabled: false                 # Disable SSH
  rdp:
    enabled: true
    host: "10.10.10.102"
    port: 3389
```

## Running Specific Test Cases

### Run a Single Test
You can modify `test_cases.yaml` to include only one test:
```yaml
test_cases:
  - name: "TC001_Only_This"
    # ... configuration ...
```

### Run Multiple Tests in Parallel
The framework will run them based on `max_parallel_workers` in `config.yaml`:
```yaml
execution:
  max_parallel_workers: 4          # Run up to 4 tests in parallel
```

## Execution Flow

For each test case:

```
1. Authentication
   └─ Register (if needed) & Login
      └─ Get Bearer token

2. Pre-Fetcher (Stage 1)
   ├─ Fetch tenants (if enabled)
   ├─ Fetch virtual services (if enabled)
   └─ Fetch service engines (if enabled)

3. Pre-Validation (Stage 2)
   ├─ Find target VS by name
   └─ Validate it's enabled (if enabled)

4. Task/Trigger (Stage 3)
   ├─ Make PUT request with action (disable/enable)
   └─ Execute mock SSH/RDP (if enabled)

5. Post-Validation (Stage 4)
   ├─ Fetch target VS again
   └─ Validate final state matches expected (if enabled)

6. Results
   └─ PASSED or FAILED
```

## Tips & Best Practices

1. **Keep test names descriptive**: Use names like `TC001_Disable_VS_Primary`
2. **One concern per test**: Each test should test one thing
3. **Use parallel execution**: Set `max_parallel_workers` to 2-4 for speed
4. **Log everything**: Enable SSH/RDP mocks for validation traces
5. **Use meaningful descriptions**: Help others understand test purpose
6. **Start simple**: Begin with basic disable/enable before complex scenarios
7. **Verify state changes**: Always use post-validation for critical tests
8. **Monitor logs**: Check `logs/test_execution.log` for detailed info

---

**Last Updated**: January 2024
