# Git Bash Quick Commands

## Project Setup

### 1. Navigate to Project
```bash
cd "/c/Users/Admin/Desktop/Avi load balancer/avi-test-framework"
```

Or if already in the parent directory:
```bash
cd avi-test-framework
```

### 2. Install Python Dependencies
```bash
pip install -r requirements.txt
```

### 3. Install Frontend Dependencies
```bash
cd frontend && npm install && cd ..
```

## Running Tests

### Run All Tests (Default)
```bash
python main.py
```

### Run with Custom Options
```bash
python main.py --parallel 2 --log-level INFO
```

### Run with Debug Output
```bash
python main.py --log-level DEBUG
```

### Run with Different Config
```bash
python main.py --config config/config.yaml --test-cases config/test_cases.yaml
```

## Frontend

### Start Development Server
```bash
cd frontend && npm run dev
```

### Build for Production
```bash
cd frontend && npm run build
```

## Logs

### View Latest Logs
```bash
cat logs/test_execution.log
```

### View Last 50 Lines
```bash
tail -50 logs/test_execution.log
```

### Follow Logs in Real-time
```bash
tail -f logs/test_execution.log
```

### Clear Old Logs
```bash
rm logs/test_execution.log
```

## Configuration

### Edit API Credentials
```bash
nano config/config.yaml
```

Or using vim:
```bash
vim config/config.yaml
```

### View Current Config
```bash
cat config/config.yaml
```

### View Test Cases
```bash
cat config/test_cases.yaml
```

## Project Structure

### List All Files
```bash
ls -la
```

### List Core Modules
```bash
ls -la core/
```

### List Config Files
```bash
ls -la config/
```

### List Logs
```bash
ls -la logs/
```

## Testing

### Run with Python Directly
```bash
python main.py
```

### Run with Environment Variable
```bash
export PYTHONPATH=$(pwd) && python main.py
```

### Run Python Script to Verify Installation
```bash
python -c "import requests; import yaml; print('✓ All dependencies installed')"
```

## Troubleshooting Commands

### Check Python Version
```bash
python --version
```

### Check pip Version
```bash
pip --version
```

### List Installed Packages
```bash
pip list
```

### Verify Framework Imports
```bash
python -c "from core.api_client import AviAPIClient; print('✓ Core modules working')"
```

### Check if Port 3000 is Available (for frontend)
```bash
netstat -tuln | grep 3000
```

Or check if npm is running:
```bash
lsof -i :3000
```

## Development Workflow

### 1. Setup
```bash
cd "/c/Users/Admin/Desktop/Avi load balancer/avi-test-framework"
pip install -r requirements.txt
```

### 2. Update Config
```bash
nano config/config.yaml
# Edit username and password
```

### 3. Register User (First Time)
```bash
curl -X POST https://semantic-brandea-banao-dc049ed0.koyeb.app/register \
  -H "Content-Type: application/json" \
  -d '{"username":"your_username","password":"your_password"}'
```

### 4. Run Tests
```bash
python main.py
```

### 5. View Results
```bash
cat logs/test_execution.log
```

## Multiple Terminal Sessions

### Terminal 1: Backend Tests
```bash
python main.py
```

### Terminal 2: Frontend Development
```bash
cd frontend && npm run dev
```

### Terminal 3: Monitoring Logs
```bash
tail -f logs/test_execution.log
```

## Useful Aliases (Optional)

Add to your shell profile (`~/.bashrc` or `~/.bash_profile`):

```bash
alias avi-test="cd '/c/Users/Admin/Desktop/Avi load balancer/avi-test-framework' && python main.py"
alias avi-logs="tail -f '/c/Users/Admin/Desktop/Avi load balancer/avi-test-framework/logs/test_execution.log'"
alias avi-frontend="cd '/c/Users/Admin/Desktop/Avi load balancer/avi-test-framework/frontend' && npm run dev"
```

Then you can simply use:
```bash
avi-test                # Run tests
avi-logs                # View logs
avi-frontend            # Start frontend
```

## Git Commands (if version control needed)

### Initialize Git Repository
```bash
git init
git add .
git commit -m "Initial commit: Avi test framework"
```

### View Status
```bash
git status
```

### View Logs
```bash
git log --oneline
```

## Path Reference

```
Project Root:    /c/Users/Admin/Desktop/Avi\ load\ balancer/avi-test-framework
Config Files:    /c/Users/Admin/Desktop/Avi\ load\ balancer/avi-test-framework/config
Core Modules:    /c/Users/Admin/Desktop/Avi\ load\ balancer/avi-test-framework/core
Frontend:        /c/Users/Admin/Desktop/Avi\ load\ balancer/avi-test-framework/frontend
Logs:            /c/Users/Admin/Desktop/Avi\ load\ balancer/avi-test-framework/logs
```

## Quick Test Commands

### Test 1: Verify Installation
```bash
python -c "from core.api_client import AviAPIClient; print('✓ Installation OK')"
```

### Test 2: Load Configuration
```bash
python -c "import yaml; print(yaml.safe_load(open('config/config.yaml')))"
```

### Test 3: Run Framework
```bash
python main.py --log-level DEBUG 2>&1 | head -50
```

## Tips

1. **Use `cd` with quotes** for paths with spaces:
   ```bash
   cd "/c/Users/Admin/Desktop/Avi load balancer/avi-test-framework"
   ```

2. **Use backslash for spaces** in commands:
   ```bash
   cd /c/Users/Admin/Desktop/Avi\ load\ balancer/avi-test-framework
   ```

3. **View file contents**:
   ```bash
   cat readme.md          # Short files
   less readme.md         # Large files (use q to quit)
   ```

4. **Edit files**:
   ```bash
   nano config.yaml       # Simple editor
   vim config.yaml        # Advanced editor
   ```

5. **Run in background**:
   ```bash
   nohup python main.py > test.log 2>&1 &
   ```

---

**Last Updated**: January 2024
