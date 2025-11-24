#!/bin/bash
# Unix/Linux/Mac script to launch the Grain Counter GUI

echo "Starting Grain Counter GUI..."
python3 grain_counter_gui.py

if [ $? -ne 0 ]; then
    echo ""
    echo "Error: Failed to launch GUI"
    echo ""
    echo "Possible issues:"
    echo "  1. Python 3 is not installed"
    echo "  2. Dependencies are not installed"
    echo ""
    echo "Solutions:"
    echo "  - Install Python 3.8+ from python.org or your package manager"
    echo "  - Run: pip3 install -r requirements.txt"
    echo ""
    read -p "Press Enter to continue..."
fi

