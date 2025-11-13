import os
import sys

def setup_project():
    """Setup the project structure and create necessary directories"""
    print("Setting up Image Recognition System...")
    
    # Create templates directory
    if not os.path.exists('templates'):
        os.makedirs('templates')
        print("Created templates directory")
    
    # Create uploads directory
    if not os.path.exists('uploads'):
        os.makedirs('uploads')
        print("Created uploads directory")
    
    # Create static directory for future use
    if not os.path.exists('static'):
        os.makedirs('static')
        print("Created static directory")
    
    print("Project setup completed!")

def check_dependencies():
    """Check if required dependencies are installed"""
    required_packages = [
        'flask',
        'tensorflow',
        'opencv-python',
        'numpy',
        'Pillow'
    ]
    
    missing_packages = []
    
    for package in required_packages:
        try:
            if package == 'opencv-python':
                import cv2
            elif package == 'Pillow':
                from PIL import Image
            else:
                __import__(package)
        except ImportError:
            missing_packages.append(package)
    
    if missing_packages:
        print("Missing packages detected:")
        for package in missing_packages:
            print(f"  - {package}")
        print("\nPlease install them using:")
        print("  pip install -r requirements.txt")
        return False
    else:
        print("All dependencies are installed!")
        return True

def create_model_if_not_exists():
    """Create a placeholder model if it doesn't exist"""
    if not os.path.exists('image_classifier.h5'):
        print("Creating placeholder model...")
        # We'll create a simple model here
        try:
            import tensorflow as tf
            from tensorflow.keras import layers, models
            import numpy as np
            
            model = models.Sequential([
                layers.Conv2D(32, (3, 3), activation='relu', input_shape=(32, 32, 3)),
                layers.MaxPooling2D((2, 2)),
                layers.Conv2D(64, (3, 3), activation='relu'),
                layers.MaxPooling2D((2, 2)),
                layers.Conv2D(64, (3, 3), activation='relu'),
                layers.Flatten(),
                layers.Dense(64, activation='relu'),
                layers.Dense(10, activation='softmax')
            ])
            
            model.compile(
                optimizer='adam',
                loss='sparse_categorical_crossentropy',
                metrics=['accuracy']
            )
            
            # Create dummy weights
            dummy_input = np.random.random((1, 32, 32, 3))
            _ = model(dummy_input)
            
            model.save('image_classifier.h5')
            print("Placeholder model created successfully!")
        except Exception as e:
            print(f"Could not create model: {e}")
            print("Don't worry - you can still run the app, but predictions won't work until you install TensorFlow.")

if __name__ == "__main__":
    setup_project()
    
    print("\nChecking dependencies...")
    deps_ok = check_dependencies()
    
    print("\nChecking model...")
    create_model_if_not_exists()
    
    print("\nSetup complete!")
    print("To run the application:")
    print("  python app.py")