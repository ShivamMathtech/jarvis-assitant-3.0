#!/bin/bash
# JARVIS Startup Script

echo "========================================"
echo "  J.A.R.V.I.S. System v3.0"
echo "  Production-Grade Voice Assistant"
echo "========================================"
echo ""

# Check Python
if ! command -v python3 &> /dev/null; then
    echo "Error: Python 3 is not installed"
    exit 1
fi

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
source venv/bin/activate

# Install dependencies
echo "Installing dependencies..."
pip install -r requirements.txt

# Create logs directory
mkdir -p logs

echo ""
echo "Starting JARVIS..."
echo "Press Ctrl+C to stop"
echo ""

python app.py
