import tensorflow as tf
from tensorflow.keras import layers, models
from tensorflow.keras.datasets import cifar10
from tensorflow.keras.utils import to_categorical
import numpy as np
import matplotlib.pyplot as plt
import os

def load_and_preprocess_data():
    """Load and preprocess the CIFAR-10 dataset"""
    # Load CIFAR-10 dataset
    (x_train, y_train), (x_test, y_test) = cifar10.load_data()
    
    # Normalize pixel values to range [0, 1]
    x_train = x_train.astype('float32') / 255.0
    x_test = x_test.astype('float32') / 255.0
    
    # Convert labels to categorical one-hot encoding
    y_train = to_categorical(y_train, 10)
    y_test = to_categorical(y_test, 10)
    
    return (x_train, y_train), (x_test, y_test)

def create_cnn_model():
    """Create a CNN model for image classification"""
    model = models.Sequential([
        # First convolutional block
        layers.Conv2D(32, (3, 3), activation='relu', input_shape=(32, 32, 3)),
        layers.BatchNormalization(),
        layers.Conv2D(32, (3, 3), activation='relu'),
        layers.MaxPooling2D((2, 2)),
        layers.Dropout(0.25),
        
        # Second convolutional block
        layers.Conv2D(64, (3, 3), activation='relu'),
        layers.BatchNormalization(),
        layers.Conv2D(64, (3, 3), activation='relu'),
        layers.MaxPooling2D((2, 2)),
        layers.Dropout(0.25),
        
        # Third convolutional block
        layers.Conv2D(128, (3, 3), activation='relu'),
        layers.BatchNormalization(),
        layers.Dropout(0.25),
        
        # Fully connected layers
        layers.Flatten(),
        layers.Dense(512, activation='relu'),
        layers.BatchNormalization(),
        layers.Dropout(0.5),
        layers.Dense(10, activation='softmax')  # 10 classes in CIFAR-10
    ])
    
    return model

def compile_model(model):
    """Compile the model with optimizer, loss function and metrics"""
    model.compile(
        optimizer='adam',
        loss='categorical_crossentropy',
        metrics=['accuracy']
    )
    return model

def train_model(model, x_train, y_train, x_test, y_test):
    """Train the model"""
    # Define callbacks
    early_stopping = tf.keras.callbacks.EarlyStopping(
        monitor='val_loss',
        patience=5,
        restore_best_weights=True
    )
    
    reduce_lr = tf.keras.callbacks.ReduceLROnPlateau(
        monitor='val_loss',
        factor=0.2,
        patience=3,
        min_lr=0.001
    )
    
    # Train the model
    history = model.fit(
        x_train, y_train,
        batch_size=32,
        epochs=20,
        validation_data=(x_test, y_test),
        callbacks=[early_stopping, reduce_lr],
        verbose=1
    )
    
    return history

def plot_training_history(history):
    """Plot training history"""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 4))
    
    # Plot training & validation accuracy
    ax1.plot(history.history['accuracy'], label='Training Accuracy')
    ax1.plot(history.history['val_accuracy'], label='Validation Accuracy')
    ax1.set_title('Model Accuracy')
    ax1.set_xlabel('Epoch')
    ax1.set_ylabel('Accuracy')
    ax1.legend()
    
    # Plot training & validation loss
    ax2.plot(history.history['loss'], label='Training Loss')
    ax2.plot(history.history['val_loss'], label='Validation Loss')
    ax2.set_title('Model Loss')
    ax2.set_xlabel('Epoch')
    ax2.set_ylabel('Loss')
    ax2.legend()
    
    plt.tight_layout()
    plt.savefig('training_history.png')
    plt.close()

def evaluate_model(model, x_test, y_test):
    """Evaluate the model"""
    test_loss, test_acc = model.evaluate(x_test, y_test, verbose=0)
    print(f'Test accuracy: {test_acc:.4f}')
    print(f'Test loss: {test_loss:.4f}')
    return test_loss, test_acc

def save_model(model, filename='image_classifier.h5'):
    """Save the trained model"""
    model.save(filename)
    print(f'Model saved as {filename}')

def train_imagenet_model():
    """Example of how to use a pre-trained ImageNet model"""
    print("To use a model that can classify a wider variety of images, you can use a pre-trained model like ResNet50:")
    print()
    print("Example code:")
    print("```python")
    print("from tensorflow.keras.applications import ResNet50")
    print("from tensorflow.keras.applications.resnet50 import preprocess_input, decode_predictions")
    print("from tensorflow.keras.preprocessing import image as keras_image")
    print("import numpy as np")
    print()
    print("# Load pre-trained ResNet50 model with ImageNet weights")
    print("model = ResNet50(weights='imagenet')")
    print()
    print("# Load and preprocess an image")
    print("img_path = 'path_to_your_image.jpg'")
    print("img = keras_image.load_img(img_path, target_size=(224, 224))")
    print("x = keras_image.img_to_array(img)")
    print("x = np.expand_dims(x, axis=0)")
    print("x = preprocess_input(x)")
    print()
    print("# Make predictions")
    print("preds = model.predict(x)")
    print("decoded_preds = decode_predictions(preds, top=3)[0]")
    print("for pred in decoded_preds:")
    print("    print(f'{pred[1]}: {pred[2]:.2f}')")
    print("```")
    print()
    print("This approach allows classification of over 1000 different object categories from the ImageNet dataset.")

def main():
    """Main function to train the image classifier"""
    print("Loading and preprocessing data...")
    (x_train, y_train), (x_test, y_test) = load_and_preprocess_data()
    print(f"Training data shape: {x_train.shape}")
    print(f"Test data shape: {x_test.shape}")
    
    print("Creating CNN model...")
    model = create_cnn_model()
    
    # Display model architecture
    model.summary()
    
    print("Compiling model...")
    model = compile_model(model)
    
    print("Training model...")
    history = train_model(model, x_train, y_train, x_test, y_test)
    
    print("Plotting training history...")
    plot_training_history(history)
    
    print("Evaluating model...")
    evaluate_model(model, x_test, y_test)
    
    print("Saving model...")
    save_model(model)
    
    print("\nNote: This model is trained on CIFAR-10 dataset with only 10 categories.")
    print("For a model that can classify a wider variety of images, consider using a pre-trained model like ResNet50.")
    train_imagenet_model()
    
    print("\nTraining completed!")

if __name__ == "__main__":
    main()