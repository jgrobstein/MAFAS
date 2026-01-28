#!/bin/bash
# Setup script for Multi-Agent Financial Analysis System

echo "=========================================="
echo "🤖 Financial Analysis System Setup"
echo "=========================================="

# Check Python version
echo "Checking Python version..."
python_version=$(python3 --version 2>&1 | awk '{print $2}')
echo "Python version: $python_version"

# Check if Ollama is installed
echo ""
echo "Checking Ollama installation..."
if command -v ollama &> /dev/null; then
    echo "✅ Ollama is installed"
    ollama_version=$(ollama --version 2>&1)
    echo "Ollama version: $ollama_version"
else
    echo "❌ Ollama is not installed"
    echo ""
    echo "Please install Ollama first:"
    echo "Visit: https://ollama.com/download"
    echo ""
    echo "Or run (Linux/Mac):"
    echo "curl -fsSL https://ollama.com/install.sh | sh"
    exit 1
fi

# Check if Ollama is running
echo ""
echo "Checking if Ollama is running..."
if curl -s http://localhost:11434/api/tags > /dev/null 2>&1; then
    echo "✅ Ollama is running"
else
    echo "⚠️  Ollama is not running"
    echo "Starting Ollama in background..."
    ollama serve &
    sleep 3
    
    if curl -s http://localhost:11434/api/tags > /dev/null 2>&1; then
        echo "✅ Ollama started successfully"
    else
        echo "❌ Failed to start Ollama"
        echo "Please start Ollama manually: ollama serve"
        exit 1
    fi
fi

# Check if llama3.1:8b model is available
echo ""
echo "Checking for llama3.1:8b model..."
if ollama list | grep -q "llama3.1:8b"; then
    echo "✅ llama3.1:8b model is available"
else
    echo "⚠️  llama3.1:8b model not found"
    echo "Downloading llama3.1:8b model (this may take a while)..."
    ollama pull llama3.1:8b
    
    if [ $? -eq 0 ]; then
        echo "✅ Model downloaded successfully"
    else
        echo "❌ Failed to download model"
        exit 1
    fi
fi

# Create virtual environment
echo ""
echo "Creating Python virtual environment..."
if [ -d "venv" ]; then
    echo "⚠️  Virtual environment already exists"
    read -p "Do you want to recreate it? (y/n): " recreate
    if [ "$recreate" = "y" ]; then
        rm -rf venv
        python3 -m venv venv
        echo "✅ Virtual environment recreated"
    fi
else
    python3 -m venv venv
    echo "✅ Virtual environment created"
fi

# Activate virtual environment
echo ""
echo "Activating virtual environment..."
source venv/bin/activate

# Upgrade pip
echo ""
echo "Upgrading pip..."
pip install --upgrade pip

# Install dependencies
echo ""
echo "Installing dependencies..."
pip install -r requirements.txt

if [ $? -eq 0 ]; then
    echo "✅ Dependencies installed successfully"
else
    echo "❌ Failed to install dependencies"
    exit 1
fi

# Test installation
echo ""
echo "Testing installation..."
python3 -c "
import langchain
import langgraph
import yfinance
from langchain_community.chat_models import ChatOllama
from langchain_community.tools import DuckDuckGoSearchRun
print('✅ All imports successful')
"

if [ $? -eq 0 ]; then
    echo "✅ Installation test passed"
else
    echo "❌ Installation test failed"
    exit 1
fi

# Create output directory
echo ""
echo "Creating output directory..."
mkdir -p outputs
echo "✅ Output directory created"

echo ""
echo "=========================================="
echo "✅ Setup Complete!"
echo "=========================================="
echo ""
echo "To get started:"
echo "1. Activate the virtual environment:"
echo "   source venv/bin/activate"
echo ""
echo "2. Run the example usage script:"
echo "   python example_usage.py"
echo ""
echo "3. Or run your own analysis:"
echo "   python financial_analysis_system.py"
echo ""
echo "4. For specific examples:"
echo "   python example_usage.py 1"
echo "   python example_usage.py 2"
echo "   etc."
echo ""
echo "=========================================="
