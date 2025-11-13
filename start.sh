#!/bin/bash

echo "Image Recognition System - Startup Script"
echo "========================================"
echo
echo "This script will help you set up and run the Image Recognition System."
echo

# Check if Python is installed
if ! command -v python3 &> /dev/null
then
    echo "ERROR: Python 3 is not installed or not in PATH."
    echo "Please install Python 3.7 or higher and try again."
    echo
    read -p "Press any key to continue..."
    exit 1
fi

echo "Python is installed."
echo

# Check if pip is available
if ! command -v pip3 &> /dev/null
then
    echo "ERROR: pip3 is not available."
    echo "Please ensure pip is installed with Python."
    echo
    read -p "Press any key to continue..."
    exit 1
fi

echo "pip3 is available."
echo

# Install dependencies
echo "Installing required dependencies..."
pip3 install -r requirements.txt
if [ $? -ne 0 ]; then
    echo "ERROR: Failed to install dependencies."
    echo "Please check your internet connection and try again."
    echo
    read -p "Press any key to continue..."
    exit 1
fi

echo
echo "Dependencies installed successfully."
echo

# Run the setup script
echo "Running project setup..."
python3 setup.py
if [ $? -ne 0 ]; then
    echo "WARNING: Setup script encountered issues, but continuing..."
    echo
fi

echo
echo "Setup completed."
echo

# Start the application
echo "Starting the Image Recognition System..."
echo
echo "The application will be available at http://localhost:5000"
echo "Press Ctrl+C to stop the application."
echo
python3 app.py