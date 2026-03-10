#!/bin/bash

# Caesar Cipher Tool - Application Launcher
# This script handles environment setup and launches the GUI application

echo "================================"
echo "Caesar Cipher Tool - Launcher"
echo "================================"
echo ""

# Check Python installation
if ! command -v python3 &> /dev/null; then
    echo "❌ Error: Python 3 is not installed"
    echo "Please install Python 3.7 or higher"
    exit 1
fi

echo "✓ Python 3 found: $(python3 --version)"
echo ""

# Check for matplotlib (optional but recommended)
if python3 -c "import matplotlib" 2>/dev/null; then
    echo "✓ matplotlib found (visualization enabled)"
else
    echo "⚠ Warning: matplotlib not found"
    echo "Visualization features will be disabled"
    echo "To enable: pip install matplotlib"
    echo ""
fi

# Check for tkinter
if ! python3 -m tkinter &> /dev/null; then
    echo "❌ Error: tkinter is not installed"
    echo "Please install tkinter:"
    echo "  Ubuntu/Debian: sudo apt-get install python3-tk"
    echo "  macOS: brew install python-tk"
    echo "  Windows: tkinter is included with Python"
    exit 1
fi

echo "✓ tkinter found (GUI enabled)"
echo ""

# Get script directory
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# Create logs directory if needed
mkdir -p "$SCRIPT_DIR/logs"

# Launch the application
echo "Starting Caesar Cipher Tool..."
echo ""

cd "$SCRIPT_DIR"
python3 main.py

# Exit with Python's exit code
exit $?
