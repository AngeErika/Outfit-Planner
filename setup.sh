#!/bin/bash

# OutfitPlanner Setup Script
# This script sets up the development environment

echo "🎀 Welcome to OutfitPlanner Setup! 🎀"
echo "======================================"

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3 first."
    exit 1
fi

echo "✅ Python 3 found: $(python3 --version)"

# Check if MySQL is installed
if ! command -v mysql &> /dev/null; then
    echo "⚠️  MySQL is not found. Make sure MySQL is installed and running."
fi

# Create virtual environment
echo ""
echo "📦 Creating virtual environment..."
python3 -m venv venv

# Activate virtual environment
echo "🔧 Activating virtual environment..."
source venv/bin/activate

# Upgrade pip
echo "⬆️  Upgrading pip..."
pip install --upgrade pip

# Install dependencies
echo "📥 Installing dependencies..."
pip install -r requirements.txt

# Create config file from example
if [ ! -f "config.py" ]; then
    echo "📝 Creating config.py from template..."
    cp config.example.py config.py
    echo "⚠️  Please edit config.py with your MySQL credentials!"
else
    echo "✅ config.py already exists"
fi

echo ""
echo "======================================"
echo "✨ Setup Complete! ✨"
echo ""
echo "Next steps:"
echo "1. Edit config.py with your MySQL credentials"
echo "2. Run: mysql -u root -p < schema.sql"
echo "3. Run: source venv/bin/activate"
echo "4. Run: python OutfitplannerBackend/OutfitPlannerApp.py"
echo "5. Open browser: http://localhost:5001"
echo ""
echo "Happy outfit planning! 🎀"
