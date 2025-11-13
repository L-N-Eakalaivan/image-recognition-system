import tensorflow as tf
from tensorflow.keras import layers, models
import numpy as np
import os

def create_simple_model():
    """Create a simple CNN model for demonstration purposes"""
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
    return model

def create_placeholder_model():
    """Create and save a placeholder model for immediate use"""
    print("Creating placeholder model...")
    
    # Create a simple model
    model = create_simple_model()
    
    # Compile the model
    model.compile(
        optimizer='adam',
        loss='sparse_categorical_crossentropy',
        metrics=['accuracy']
    )
    
    # Create dummy weights (since we're not training)
    # This will allow the model to load without errors
    dummy_input = np.random.random((1, 32, 32, 3))
    dummy_labels = np.random.randint(0, 10, (1,))
    
    # Build the model by calling it once
    _ = model(dummy_input)
    
    # Save the model
    model.save('image_classifier.h5')
    print("Placeholder model saved as 'image_classifier.h5'")
    print("Note: This is a placeholder model. For better accuracy, train the model using 'model_training.py'")

if __name__ == "__main__":
    create_placeholder_model()