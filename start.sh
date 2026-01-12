#!/bin/bash

echo "==============================================="
echo "   AI-Powered Resume Analyzer - Quick Start"
echo "==============================================="
echo ""

# Check Python installation
echo "Checking Python installation..."
if ! command -v python3 &> /dev/null; then
    echo "ERROR: Python 3 is not installed"
    echo "Please install Python 3.8 or higher"
    exit 1
fi
python3 --version
echo ""

# Create virtual environment if it doesn't exist
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
    echo "Virtual environment created."
    echo ""
fi

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate
echo ""

# Install dependencies
echo "Installing dependencies..."
pip install -r requirements.txt
if [ $? -ne 0 ]; then
    echo "ERROR: Failed to install dependencies"
    exit 1
fi
echo ""

# Download spaCy model
echo "Downloading spaCy model..."
python -m spacy download en_core_web_sm
echo ""

echo "==============================================="
echo "   Starting Flask Server..."
echo "==============================================="
echo ""
echo "Backend server will start at http://localhost:5000"
echo "Press Ctrl+C to stop the server"
echo ""

# Open browser
sleep 2
if command -v xdg-open &> /dev/null; then
    xdg-open http://localhost:5000 &
elif command -v open &> /dev/null; then
    open http://localhost:5000 &
fi

# Start server
cd backend
python app.py
