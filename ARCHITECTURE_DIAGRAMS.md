# Framework Architecture & Workflow Diagrams

## 1. Overall System Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                    AVI LOAD BALANCER API                        │
│          https://semantic-brandea-banao-dc049ed0.koyeb.app      │
└─────────────────────────────────────────────────────────────────┘
                              ▲
                              │ HTTP/HTTPS
                              │
                    ┌─────────┴────────┐
                    │                  │
            ┌───────▼──────┐    ┌──────▼────────┐
            │   API Client │    │   Web Browser │
            │ (Python)     │    │   (React UI)  │
            └───────┬──────┘    └──────┬────────┘
                    │                  │
                    └──────────┬───────┘
                               │
                    ┌──────────▼─────────┐
                    │  Test Framework    │
                    │                    │
                    │  main.py          │
                    │  core/            │
                    │  config/          │
                    │  utils/           │
                    └────────────────────┘
```

## 2. Test Execution Flow (Sequential)

```
┌──────────────────────┐
│    Start Tests       │
└──────────┬───────────┘
           │
           ▼
┌──────────────────────────────────────┐
│   Load Configuration                 │
│   - config.yaml                      │
│   - test_cases.yaml                  │
└──────────┬───────────────────────────┘
           │
           ▼
┌──────────────────────────────────────┐
│  Initialize Thread Pool              │
│  max_workers = 2 (configurable)      │
└──────────┬───────────────────────────┘
           │
        ┌──┴──┬──────┬──────┐
        │     │      │      │
        ▼     ▼      ▼      ▼
    Test1  Test2  Test3  Test4
        │     │      │      │
        └──┬──┴──┬───┴──┬───┘
           │     │      │
           ▼     ▼      ▼
    ┌─────────────────────────┐
    │  TestExecutor (each)    │
    │  4-Stage Workflow       │
    └──────────┬──────────────┘
               │
               ▼
        ┌──────────────┐
        │  Aggregate   │
        │  Results     │
        └──────┬───────┘
               │
               ▼
        ┌──────────────┐
        │   Summary    │
        │   Report     │
        └──────┬───────┘
               │
               ▼
        ┌──────────────┐
        │  Exit Code   │
        │  (0 or 1)    │
        └──────────────┘
```

## 3. 4-Stage Test Workflow (Detailed)

```
┌─────────────────────────────────────────────────────────┐
│           Single Test Case Execution                    │
└──────────────────────┬──────────────────────────────────┘
                       │
        ┌──────────────▼──────────────┐
        │  Stage 0: Authentication    │
        │  ─────────────────────      │
        │  1. Register (if needed)    │
        │  2. Login with credentials  │
        │  3. Get Bearer Token        │
        │  4. Set Auth Header         │
        └──────────────┬──────────────┘
                       │
        ┌──────────────▼──────────────┐
        │ Stage 1: Pre-Fetcher        │
        │ ───────────────────────     │
        │ if fetch_tenants=true:      │
        │   GET /api/tenant           │
        │   Log: "N tenants"          │
        │                             │
        │ if fetch_virtualservices:   │
        │   GET /api/virtualservice   │
        │   Log: "N virtual services" │
        │                             │
        │ if fetch_serviceengines:    │
        │   GET /api/serviceengine    │
        │   Log: "N service engines"  │
        └──────────────┬──────────────┘
                       │
        ┌──────────────▼──────────────────────┐
        │ Stage 2: Pre-Validation             │
        │ ────────────────────────────        │
        │ 1. Find target VS by name           │
        │    GET /api/virtualservice          │
        │    Search: name == "target-vs"      │
        │    Extract: UUID from result        │
        │                                     │
        │ 2. Validate VS is enabled           │
        │    GET /api/virtualservice/{uuid}   │
        │    Check: enabled == true           │
        │    Fail if not enabled              │
        └──────────────┬──────────────────────┘
                       │
        ┌──────────────▼──────────────────────┐
        │ Stage 3: Task/Trigger               │
        │ ───────────────────────             │
        │ 1. Prepare payload                  │
        │    action = "disable"               │
        │    payload = {"enabled": false}     │
        │                                     │
        │ 2. Send PUT request                 │
        │    PUT /api/virtualservice/{uuid}   │
        │    Body: {"enabled": false}         │
        │    Header: Bearer <token>           │
        │                                     │
        │ 3. Execute mock components          │
        │    if SSH enabled:                  │
        │      ssh.connect(host)              │
        │      ssh.execute(commands...)       │
        │      ssh.disconnect()               │
        │                                     │
        │    if RDP enabled:                  │
        │      rdp.connect(host)              │
        │      rdp.validate()                 │
        │      rdp.disconnect()               │
        └──────────────┬──────────────────────┘
                       │
        ┌──────────────▼──────────────────────┐
        │ Stage 4: Post-Validation            │
        │ ───────────────────────             │
        │ 1. Fetch resource again             │
        │    GET /api/virtualservice/{uuid}   │
        │                                     │
        │ 2. Verify state changed             │
        │    expected_enabled = false         │
        │    actual_enabled = response.value  │
        │    Compare: actual == expected      │
        │    Fail if mismatch                 │
        │                                     │
        │ 3. Log result                       │
        │    "[OK] State verified"            │
        └──────────────┬──────────────────────┘
                       │
            ┌──────────▼──────────┐
            │   Success or Fail?  │
            └──────────┬──────────┘
                       │
         ┌─────────────┴──────────────┐
         │                            │
    ┌────▼──────┐            ┌───────▼────┐
    │  PASSED   │            │  FAILED    │
    │           │            │            │
    │ Return:   │            │ Raise:     │
    │ status:   │            │ Exception  │
    │ PASSED    │            │            │
    └───────────┘            └────────────┘
```

## 4. Authentication Flow

```
┌────────────────────────────────────┐
│   Start: No Token                  │
└────────────┬───────────────────────┘
             │
             ▼
┌────────────────────────────────────┐
│ Step 1: Register                   │
│ POST /register                     │
│ Body: {                            │
│   "username": "user",              │
│   "password": "pass"               │
│ }                                  │
└────────────┬───────────────────────┘
             │
    ┌────────┴────────┐
    │                 │
┌───▼──┐         ┌────▼─────┐
│ 201  │         │ 400 (OK)  │
│ New  │         │ Already   │
│ User │         │ Exists    │
└───┬──┘         └────┬──────┘
    │                 │
    └────────┬────────┘
             │
             ▼
┌────────────────────────────────────┐
│ Step 2: Login                      │
│ POST /login                        │
│ Auth: Basic (username:password)    │
└────────────┬───────────────────────┘
             │
    ┌────────┴────────┐
    │                 │
┌───▼──┐         ┌────▼─────┐
│ 200  │         │ 401       │
│ OK   │         │ Failed    │
└───┬──┘         └───────────┘
    │
    ▼
┌────────────────────────────────────┐
│ Step 3: Get Token from Response    │
│ {                                  │
│   "token": "abc123def456..."       │
│ }                                  │
└────────────┬───────────────────────┘
             │
             ▼
┌────────────────────────────────────┐
│ Step 4: Store Token                │
│ self.token = "abc123def456..."     │
└────────────┬───────────────────────┘
             │
             ▼
┌────────────────────────────────────┐
│ Step 5: Set Auth Header for        │
│ All Future Requests                │
│                                    │
│ Authorization: Bearer <token>      │
└────────────────────────────────────┘
```

## 5. API Call Sequence

```
Test Start
    │
    ├─ GET /api/tenant
    │  Response: [Tenant1, Tenant2, ...]
    │
    ├─ GET /api/virtualservice
    │  Response: [VS1, VS2, VS3, ...]
    │
    ├─ GET /api/serviceengine
    │  Response: [SE1, SE2, ...]
    │
    ├─ GET /api/virtualservice
    │  Purpose: Find target VS by name
    │  Response: [VS1 {name: "backend-vs-t1r_1000-1", uuid: "xxx"}, ...]
    │
    ├─ GET /api/virtualservice/{uuid}
    │  Purpose: Verify initial state
    │  Response: {name: "backend-vs-t1r_1000-1", enabled: true, uuid: "xxx"}
    │
    ├─ PUT /api/virtualservice/{uuid}
    │  Purpose: Execute operation
    │  Body: {"enabled": false}
    │  Response: {name: "...", enabled: false, uuid: "xxx"}
    │
    ├─ GET /api/virtualservice/{uuid}
    │  Purpose: Verify final state
    │  Response: {name: "...", enabled: false, uuid: "xxx"}
    │
    └─ Test Complete
```

## 6. Data Flow Between Components

```
┌─────────────────────────────────────────────────────────┐
│                      main.py                            │
│  - Load config YAML                                     │
│  - Load test cases YAML                                 │
│  - Setup logging                                        │
│  - Create ThreadPoolExecutor                            │
└────────────┬────────────────────────────────────────────┘
             │
             │ Config Dict
             ▼
     ┌──────────────────┐
     │  TestExecutor    │
     │                  │
     │  for each test   │
     └────────┬─────────┘
              │
    ┌─────────┼─────────┬──────────────┐
    │         │         │              │
    │         ▼         ▼              ▼
    │    ┌────────┐ ┌────────┐ ┌──────────┐
    │    │ Fetcher│ │ Validator│ │API Client│
    │    └────────┘ └────────┘ └──────────┘
    │         │         │              │
    │         │    ┌────┴──────────────┘
    │         │    │
    │         │    ▼
    │         │ ┌──────────────────────┐
    │         │ │  AviAPIClient        │
    │         │ │  - authenticate()    │
    │         │ │  - get_tenants()     │
    │         │ │  - get_vservices()   │
    │         │ │  - get_service_eng() │
    │         │ │  - update_vs()       │
    │         │ └──────────┬───────────┘
    │         │            │
    │         │            │ HTTP Requests
    │         │            │ with Bearer Token
    │         │            │
    │         │            ▼
    │         │  ┌──────────────────────┐
    │         │  │  Avi API Server      │
    │         │  └──────────────────────┘
    │         │
    │         └──────────────┐
    │                        │
    └────────────┬───────────┘
                 │
                 ▼
        ┌────────────────┐
        │  Results Dict  │
        │  - test_case   │
        │  - status      │
        │  - vs_uuid     │
        │  - prefetch_data│
        └────────────────┘
```

## 7. Parallel Execution Timeline

```
Time  Test1              Test2              Test3
──────────────────────────────────────────────────
T0    │ Auth             │
      ├─ Prefetch        │
      ├─ Pre-Val         │ Auth
      │                  ├─ Prefetch
      ├─ Trigger         │
T1    │                  ├─ Pre-Val
      │                  │
      ├─ Post-Val        ├─ Trigger
      │                  │
T2    │                  ├─ Post-Val
      ├─ Complete        │                ├─ Auth
      │                  ├─ Complete      ├─ Prefetch
                                          ├─ Pre-Val
T3                                        ├─ Trigger
                                          │
                                          ├─ Post-Val
                                          ├─ Complete

Result: 3 tests in ~T3 time instead of T0+T1+T2+T3
```

## 8. Error Handling Flow

```
┌─────────────────────────────────────────┐
│    Execute Test Stage                   │
└────────────┬────────────────────────────┘
             │
    ┌────────▼────────┐
    │  Exception?     │
    └────────┬────────┘
             │
    ┌────────┴──────────────┐
    │                       │
   NO                      YES
    │                       │
    │                  ┌────▼──────────────┐
    │                  │ Log Exception     │
    │                  │ Error Details     │
    │                  │ Stack Trace       │
    │                  └────┬──────────────┘
    │                       │
    │                  ┌────▼──────────────┐
    │                  │ Return:           │
    │                  │ status: FAILED    │
    │                  │ error: msg        │
    │                  └────┬──────────────┘
    │                       │
    ├───────────────────────┤
    │                       │
    ▼                       ▼
┌──────────┐         ┌──────────────┐
│ Continue │         │ Aggregate    │
│ to Next  │         │ Error in     │
│ Test     │         │ Results      │
└──────────┘         └──────────────┘
                           │
                           ▼
                    ┌──────────────┐
                    │ Report Error │
                    │ in Summary   │
                    │ (FAILED)     │
                    └──────────────┘
```

## 9. Configuration Cascade

```
DEFAULT VALUES
    │
    ▼
config.yaml (Override)
    │
    ├─ api.base_url
    ├─ api.username
    ├─ api.password
    ├─ execution.max_parallel_workers
    ├─ execution.timeout_seconds
    ├─ logging.level
    ├─ logging.log_to_file
    └─ logging.log_directory
    │
    ▼
test_cases.yaml (Per-Test)
    │
    ├─ target.virtual_service_name
    ├─ stages.prefetch.*
    ├─ stages.pre_validation.*
    ├─ stages.trigger.action
    ├─ stages.post_validation.*
    └─ mock_components.*
    │
    ▼
Command Line Arguments
    │
    ├─ --config PATH
    ├─ --test-cases PATH
    ├─ --parallel N
    └─ --log-level LEVEL
    │
    ▼
FINAL CONFIGURATION
```

---

## Summary Diagrams

**Component Interaction**: API Client ◄─► Framework ◄─► Tests
**Data Flow**: YAML Config ─► TestExecutor ─► 4-Stage Workflow ─► Results
**Parallel Execution**: Multiple tests run simultaneously in thread pool
**API Communication**: Framework uses Bearer Token for all API calls

---

Last Updated: January 19, 2024
