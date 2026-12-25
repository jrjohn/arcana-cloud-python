#!/bin/bash
# Start all layers for testing in MICROSERVICES mode (with full HTTP communication)

set -e

# Colors
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m'

echo -e "${GREEN}Starting Microservices Mode (Local)${NC}"
echo "========================================"

# Get script directory and project root
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(dirname "$SCRIPT_DIR")"
cd "$PROJECT_ROOT"

# Activate venv
source venv/bin/activate

# Set Python path
export PYTHONPATH="$PROJECT_ROOT:$PYTHONPATH"

# Set common environment - Use MySQL for better multi-process support
export DATABASE_URL="mysql+pymysql://arcana:arcana_pass@localhost:3306/arcana_cloud_test"
export TEST_DATABASE_URL="mysql+pymysql://arcana:arcana_pass@localhost:3306/arcana_cloud_test"
# Random per run; all layers must share the same values
export SECRET_KEY="$(openssl rand -hex 32)"
export JWT_SECRET_KEY="$(openssl rand -hex 32)"
export FLASK_ENV="testing"

# Clean and initialize database
echo -e "${YELLOW}Cleaning and initializing database...${NC}"
docker exec arcana-cloud-python-mysql-1 mysql -u arcana -parcana_pass arcana_cloud_test -e "DROP DATABASE IF EXISTS arcana_cloud_test; CREATE DATABASE arcana_cloud_test CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;" 2>/dev/null || true
docker exec arcana-cloud-python-mysql-1 mysql -u root -proot_password -e "CREATE DATABASE IF NOT EXISTS arcana_cloud_test CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci; GRANT ALL PRIVILEGES ON arcana_cloud_test.* TO 'arcana'@'%'; FLUSH PRIVILEGES;" 2>/dev/null
python scripts/init_test_db.py
echo ""

# Kill any existing processes
echo -e "${YELLOW}Cleaning up existing processes...${NC}"
pkill -f "repository_server.py" 2>/dev/null || true
pkill -f "service_server.py" 2>/dev/null || true
pkill -f "controller_server.py" 2>/dev/null || true
sleep 2

# Start Repository Layer (port 5002)
echo -e "${YELLOW}Starting Repository Layer (port 5002)...${NC}"
DEPLOYMENT_MODE=microservices DEPLOYMENT_LAYER=repository PORT=5002 \
DATABASE_URL="$DATABASE_URL" TEST_DATABASE_URL="$TEST_DATABASE_URL" \
SECRET_KEY="$SECRET_KEY" JWT_SECRET_KEY="$JWT_SECRET_KEY" FLASK_ENV="$FLASK_ENV" \
python app/repository_server.py > logs/repository.log 2>&1 &
REPO_PID=$!
echo "Repository PID: $REPO_PID"
sleep 3

# Check if repository is running
if curl -f http://localhost:5002/health 2>/dev/null; then
    echo -e "${GREEN}✅ Repository Layer started${NC}"
else
    echo -e "${RED}❌ Repository Layer failed to start${NC}"
    cat logs/repository.log
    exit 1
fi

# Start Service Layer (port 5001)
echo -e "${YELLOW}Starting Service Layer (port 5001)...${NC}"
DEPLOYMENT_MODE=microservices DEPLOYMENT_LAYER=service PORT=5001 \
REPOSITORY_URL="http://localhost:5002" USER_REPO_URLS="http://localhost:5002" \
DATABASE_URL="$DATABASE_URL" TEST_DATABASE_URL="$TEST_DATABASE_URL" \
SECRET_KEY="$SECRET_KEY" JWT_SECRET_KEY="$JWT_SECRET_KEY" FLASK_ENV="$FLASK_ENV" \
python app/service_server.py > logs/service.log 2>&1 &
SERVICE_PID=$!
echo "Service PID: $SERVICE_PID"
sleep 3

# Check if service is running
if curl -f http://localhost:5001/health 2>/dev/null; then
    echo -e "${GREEN}✅ Service Layer started${NC}"
else
    echo -e "${RED}❌ Service Layer failed to start${NC}"
    cat logs/service.log
    kill $REPO_PID 2>/dev/null || true
    exit 1
fi

# Start Controller Layer (port 5003 - avoiding macOS AirPlay on 5000)
echo -e "${YELLOW}Starting Controller Layer (port 5003)...${NC}"
DEPLOYMENT_MODE=microservices DEPLOYMENT_LAYER=controller PORT=5003 \
SERVICE_URL="http://localhost:5001" USER_SERVICE_URLS="http://localhost:5001" \
DATABASE_URL="$DATABASE_URL" TEST_DATABASE_URL="$TEST_DATABASE_URL" \
SECRET_KEY="$SECRET_KEY" JWT_SECRET_KEY="$JWT_SECRET_KEY" FLASK_ENV="$FLASK_ENV" \
python app/controller_server.py > logs/controller.log 2>&1 &
CONTROLLER_PID=$!
echo "Controller PID: $CONTROLLER_PID"
sleep 3

# Check if controller is running
if curl -f http://localhost:5003/health 2>/dev/null; then
    echo -e "${GREEN}✅ Controller Layer started${NC}"
else
    echo -e "${RED}❌ Controller Layer failed to start${NC}"
    cat logs/controller.log
    kill $SERVICE_PID $REPO_PID 2>/dev/null || true
    exit 1
fi

echo ""
echo -e "${GREEN}========================================${NC}"
echo -e "${GREEN}All layers started successfully!${NC}"
echo -e "${GREEN}========================================${NC}"
echo ""
echo "Repository: http://localhost:5002/health"
echo "Service:    http://localhost:5001/health"
echo "Controller: http://localhost:5003/health"
echo ""
echo "PIDs: Repo=$REPO_PID, Service=$SERVICE_PID, Controller=$CONTROLLER_PID"
echo ""
echo "To stop all layers, run:"
echo "kill $CONTROLLER_PID $SERVICE_PID $REPO_PID"
