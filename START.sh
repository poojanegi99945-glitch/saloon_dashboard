#!/bin/bash

echo ""
echo "========================================"
echo "  SALON AI PROJECT - STARTUP SCRIPT"
echo "========================================"
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "ERROR: Python 3 is not installed"
    echo "Please install Python from https://www.python.org/"
    exit 1
fi

echo "[1/3] Checking dependencies..."

# Check if gradio is installed
python3 -c "import gradio" 2>/dev/null
if [ $? -ne 0 ]; then
    echo "[2/3] Installing required packages..."
    pip install -r requirements.txt
else
    echo "[2/3] Dependencies already installed"
fi

echo ""
echo "[3/3] Generating analysis reports..."
python3 run_all_analyses.py

echo ""
echo "========================================"
echo "   LAUNCHING GRADIO DASHBOARD"
echo "========================================"
echo ""
echo "Opening browser to: http://localhost:7860/"
echo "Press Ctrl+C to stop the server"
echo ""

python3 dashboard_gradio.py
