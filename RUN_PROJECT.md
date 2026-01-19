# 🚀 Connected Frontend + Backend - Full Stack Setup

The framework is now **fully integrated** with frontend and backend working together!

## ⚡ Quick Start (2 Steps)

### Step 1: Start Backend API (Port 8000)
```bash
cd "/c/Users/Admin/Desktop/Avi load balancer/avi-test-framework"
python api_server.py
```

### Step 2: Start Frontend UI (Port 3000)
Open a **new** terminal:
```bash
cd "/c/Users/Admin/Desktop/Avi load balancer/avi-test-framework/frontend"
npm run dev
```

### Open Browser
Go to: **http://localhost:3000**

---

## 🎯 What You'll See

1. **Dashboard** - Test statistics and controls
2. **Test Selector** - Choose which tests to run
3. **Progress Tracker** - Real-time execution progress
4. **Results View** - Detailed test outcomes
5. **Export** - Download results as JSON

---

## 🏗️ Architecture

```
Frontend (React)          Backend (Flask)       Avi API
────────────────          ──────────────        ────────
Port 3000                 Port 8000             https://...
   │                         │                      │
   ├─ Select tests ────────→ │                      │
   │                         ├─ Run tests ────────→ │
   │                         │                      │
   │ ← Results ──────────────┤ ← Results ──────────┤
   │                         │
   └─ Display results        │
```

---

## 📁 New Files Added

- **api_server.py** - Flask backend API server
- **start.sh** - Linux/Mac one-click startup script
- **start.bat** - Windows one-click startup script

---

## 💻 Different Ways to Run

### Option A: Two Terminals (Recommended)
```bash
# Terminal 1
python api_server.py

# Terminal 2
cd frontend && npm run dev
```

### Option B: One-Click Windows Startup
Double-click: **start.bat**

### Option C: Bash Script (Git Bash/Linux/Mac)
```bash
bash start.sh
```

### Option D: Manual Commands
```bash
# Backend
cd "/c/Users/Admin/Desktop/Avi load balancer/avi-test-framework"
python api_server.py

# Frontend (new terminal)
cd "/c/Users/Admin/Desktop/Avi load balancer/avi-test-framework/frontend"
npm run dev
```

---

## ✅ Verification

### Check Backend is Running
```bash
curl http://localhost:8000/health
```

Should show:
```json
{
  "status": "ok",
  "message": "API server is running",
  "version": "1.0"
}
```

### Check Frontend is Running
Open browser to: http://localhost:3000

---

## 🔧 API Endpoints

```
GET  http://localhost:8000/health         → Server health check
GET  http://localhost:8000/api/test-cases → List all tests
POST http://localhost:8000/api/run-tests  → Execute selected tests
```

---

## 📊 Workflow

```
1. Frontend loads on http://localhost:3000
2. Frontend fetches test list from backend
3. User selects tests in UI
4. User clicks "Run" button
5. Frontend sends request to backend API
6. Backend loads selected tests from YAML
7. Backend runs tests in parallel
8. Backend returns results to frontend
9. Frontend displays results in real-time
```

---

## 🎓 Usage Example

1. **Start Backend**: `python api_server.py`
2. **Start Frontend**: `npm run dev` (new terminal)
3. **Open Browser**: http://localhost:3000
4. **Select Tests**: Check the test cases you want to run
5. **Click Run**: Watch tests execute
6. **View Results**: See pass/fail status and details
7. **Export**: Download results as JSON

---

## 📝 Before Running

Make sure you've edited **config/config.yaml**:
```yaml
api:
  base_url: "https://semantic-brandea-banao-dc049ed0.koyeb.app"
  username: "your_username"    # ← Update this
  password: "your_password"    # ← Update this
```

---

## 🐛 Troubleshooting

### Port Already in Use
```bash
# Kill process on port 8000
lsof -ti:8000 | xargs kill -9

# Kill process on port 3000  
lsof -ti:3000 | xargs kill -9
```

### Flask Not Found
```bash
pip install flask flask-cors
```

### Frontend Can't Connect to Backend
- Make sure backend is running: `curl http://localhost:8000/health`
- Check no firewall blocks port 8000
- Check browser console (F12) for error messages

### npm Not Found
- Install Node.js from https://nodejs.org/
- Restart terminal after install

---

## 📚 Documentation

- **[00_START_HERE.md](00_START_HERE.md)** - Implementation summary
- **[SETUP_GUIDE.md](SETUP_GUIDE.md)** - Full setup instructions
- **[FRAMEWORK_SUMMARY.md](FRAMEWORK_SUMMARY.md)** - Architecture overview
- **[ARCHITECTURE_DIAGRAMS.md](ARCHITECTURE_DIAGRAMS.md)** - Visual diagrams
- **[TEST_CASE_EXAMPLES.md](TEST_CASE_EXAMPLES.md)** - Test patterns

---

## ✨ What's New

✅ **Flask Backend** - REST API for test execution  
✅ **Connected UI** - Frontend talks to backend  
✅ **Parallel Execution** - Tests run simultaneously through API  
✅ **Real-time Results** - See results as they complete  
✅ **Startup Scripts** - One-click launchers included  

---

## 🚀 Ready to Go!

Everything is configured and ready. Just:

1. Run backend: `python api_server.py`
2. Run frontend: `npm run dev`
3. Open: http://localhost:3000
4. Start testing!

**Happy testing!** 🎉
