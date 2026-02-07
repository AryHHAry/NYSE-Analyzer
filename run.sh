#!/bin/bash

# NYSE Blue Chips Analyzer Optimizer - Startup Script
# Author: Ary HH (aryhharyanto@proton.me)

echo "=========================================="
echo "NYSE Blue Chips Analyzer Optimizer"
echo "=========================================="
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null
then
    echo "❌ Python 3 is not installed."
    echo "Please install Python 3.8 or higher from https://www.python.org/"
    exit 1
fi

echo "✅ Python found: $(python3 --version)"

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo ""
    echo "⚠️  Virtual environment not found."
    echo "Creating virtual environment..."
    python3 -m venv venv
    
    if [ $? -eq 0 ]; then
        echo "✅ Virtual environment created successfully."
    else
        echo "❌ Failed to create virtual environment."
        exit 1
    fi
fi

# Activate virtual environment
echo ""
echo "Activating virtual environment..."
source venv/bin/activate

if [ $? -ne 0 ]; then
    echo "❌ Failed to activate virtual environment."
    exit 1
fi

# Check if requirements are installed
if [ ! -f "venv/lib/python*/site-packages/streamlit/__init__.py" ]; then
    echo ""
    echo "⚠️  Dependencies not installed."
    echo "Installing dependencies (this may take a few minutes)..."
    pip install -r requirements.txt
    
    if [ $? -eq 0 ]; then
        echo "✅ Dependencies installed successfully."
    else
        echo "❌ Failed to install dependencies."
        exit 1
    fi
else
    echo "✅ Dependencies already installed."
fi

# Run the application
echo ""
echo "=========================================="
echo "Starting NYSE Blue Chips Analyzer..."
echo "=========================================="
echo ""
echo "The application will open in your default browser."
echo "If it doesn't open automatically, visit: http://localhost:8501"
echo ""
echo "Press Ctrl+C to stop the application."
echo ""

streamlit run app.py

# Deactivate virtual environment on exit
deactivate
