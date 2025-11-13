#!/usr/bin/env python3
"""
Initialization script for the Image Recognition System
This script sets up the project structure and creates a placeholder model
"""

import os
import json

def create_directories():
    """Create necessary directories"""
    dirs = ['templates', 'uploads', 'static']
    for directory in dirs:
        if not os.path.exists(directory):
            os.makedirs(directory)
            print(f"Created directory: {directory}")

def create_placeholder_model():
    """Create a placeholder model file"""
    # Since we can't create a real model without TensorFlow,
    # we'll create a placeholder file to indicate where the model should be
    model_info = {
        "name": "Image Classifier",
        "description": "Placeholder for CNN model",
        "input_shape": "(32, 32, 3)",
        "num_classes": 10,
        "classes": [
            "airplane", "automobile", "bird", "cat", "deer",
            "dog", "frog", "horse", "ship", "truck"
        ],
        "note": "Replace this file with a trained model using model_training.py"
    }
    
    with open('model_placeholder.json', 'w') as f:
        json.dump(model_info, f, indent=2)
    
    print("Created placeholder model info: model_placeholder.json")

def main():
    """Main initialization function"""
    print("Initializing Image Recognition System...")
    print("=" * 40)
    
    create_directories()
    create_placeholder_model()
    
    print("\nInitialization complete!")
    print("\nNext steps:")
    print("1. Install dependencies: pip install -r requirements.txt")
    print("2. Run setup script: python setup.py")
    print("3. Start the application: python app.py")
    print("4. Visit http://localhost:5000 in your browser")

if __name__ == "__main__":
    main()