#!/bin/bash

# Avi Test Framework - Full Stack Startup Script
# Runs both backend API server and frontend React app

echo "======================================================================"
echo "  Avi Load Balancer Test Automation Framework"
echo "  Starting Backend API + Frontend UI"
echo "======================================================================"
echo ""

# Colors for output
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Check if dependencies are installed
echo -e "${YELLOW}Checking dependencies...${NC}"
if ! command -v python &> /dev/null; then
    echo "ERROR: Python is not installed"
    exit 1
fi

if ! python -c "import flask" 2>/dev/null; then
    echo -e "${YELLOW}Installing Python dependencies...${NC}"
    pip install -r requirements.txt
fi

if ! command -v node &> /dev/null; then
    echo "ERROR: Node.js is not installed"
    exit 1
fi

if [ ! -d "frontend/node_modules" ]; then
    echo -e "${YELLOW}Installing frontend dependencies...${NC}"
    cd frontend
    npm install
    cd ..
fi

echo -e "${GREEN}✓ Dependencies ready${NC}"
echo ""

# Start backend API server in background
echo -e "${YELLOW}Starting Backend API Server (Port 8000)...${NC}"
python api_server.py &
BACKEND_PID=$!
echo -e "${GREEN}✓ Backend API Server started (PID: $BACKEND_PID)${NC}"
sleep 2

# Start frontend in background
echo -e "${YELLOW}Starting Frontend Dev Server (Port 3000)...${NC}"
cd frontend
npm run dev &
FRONTEND_PID=$!
echo -e "${GREEN}✓ Frontend Dev Server started (PID: $FRONTEND_PID)${NC}"
cd ..

echo ""
echo "======================================================================"
echo -e "${GREEN}✓ All services started!${NC}"
echo "======================================================================"
echo ""
echo -e "${GREEN}Backend API:${NC}    http://localhost:8000"
echo -e "${GREEN}Frontend UI:${NC}    http://localhost:3000"
echo ""
echo "======================================================================"
echo "Press Ctrl+C to stop all services"
echo "======================================================================"
echo ""

# Trap Ctrl+C to kill both processes
trap "echo -e '${YELLOW}Shutting down...${NC}'; kill $BACKEND_PID $FRONTEND_PID; exit 0" SIGINT

# Wait for both processes
wait
