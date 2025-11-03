#!/bin/bash

# Intelligent Business Automation Platform - Startup Script

# Colors for output
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m' # No Color

echo "=================================================="
echo "  Odoo Telegram Automation Platform"
echo "=================================================="
echo

# Check if virtual environment exists
if [ ! -d ".venv" ]; then
    echo -e "${RED}✗ Virtual environment not found${NC}"
    echo "  Run: uv venv && uv pip install -e \".[dev]\""
    exit 1
fi

# Check if .env file exists
if [ ! -f ".env" ]; then
    echo -e "${RED}✗ .env file not found${NC}"
    echo "  Copy .env.example to .env and configure your credentials"
    echo "  Run: cp .env.example .env"
    exit 1
fi

echo -e "${GREEN}✓${NC} Environment setup verified"
echo

# Activate virtual environment
source .venv/bin/activate

# Set Python path
export PYTHONPATH=src

echo "Starting application..."
echo
echo "Press Ctrl+C to stop"
echo
echo "=================================================="
echo

# Run the application
python -m odoo_telegram.main
