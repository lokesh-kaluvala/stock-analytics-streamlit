#!/bin/bash
# Quick Setup Script for Stock Analytics Dashboard

echo "=========================================="
echo "Stock Analytics Dashboard - Quick Setup"
echo "=========================================="
echo ""

# Check Python version
echo "Checking Python version..."
python3 --version

if [ $? -ne 0 ]; then
    echo "❌ Python 3 is not installed. Please install Python 3.8 or higher."
    exit 1
fi

echo "✅ Python is installed"
echo ""

# Create virtual environment
echo "Creating virtual environment..."
python3 -m venv venv

if [ $? -ne 0 ]; then
    echo "❌ Failed to create virtual environment"
    exit 1
fi

echo "✅ Virtual environment created"
echo ""

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

if [ $? -ne 0 ]; then
    echo "❌ Failed to activate virtual environment"
    exit 1
fi

echo "✅ Virtual environment activated"
echo ""

# Install dependencies
echo "Installing dependencies..."
pip install --upgrade pip
pip install -r requirements.txt

if [ $? -ne 0 ]; then
    echo "❌ Failed to install dependencies"
    exit 1
fi

echo "✅ Dependencies installed"
echo ""

# Collect initial data
echo "Collecting initial stock data (this will take 2-3 minutes)..."
echo "Press Ctrl+C after 2-3 fetch cycles to stop and proceed"
echo ""

python collect_data.py

echo ""
echo "=========================================="
echo "Setup Complete! 🎉"
echo "=========================================="
echo ""
echo "To start the dashboard:"
echo "  source venv/bin/activate"
echo "  streamlit run app.py"
echo ""
echo "Or run data collector separately:"
echo "  source venv/bin/activate"
echo "  python collect_data.py"
echo ""
echo "=========================================="
