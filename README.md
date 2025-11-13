# Image Recognition System

This is a web-based image recognition system that allows users to upload images and receive real-time predictions using a deep learning model.

## Features

- Upload images through a web interface
- Real-time image classification
- Visual display of prediction probabilities
- Responsive design for all devices
- Automatic fallback between different model types

## Technologies Used

- **Python**: Core programming language
- **TensorFlow/Keras**: Deep learning framework for image classification
- **OpenCV**: Image processing library
- **Flask**: Web framework for the backend
- **HTML/CSS/JavaScript**: Frontend interface with Bootstrap

## Installation

1. Clone or download this repository
2. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

1. Train the model (optional - pretrained model included):
   ```bash
   python model_training.py
   ```

2. Run the Flask application:
   ```bash
   python app.py
   ```

3. Open your web browser and go to `http://localhost:5000`

## How It Works

The system now supports two different model approaches:

### Option 1: Pre-trained ResNet50 (Default)
- Uses a state-of-the-art ResNet50 model pre-trained on ImageNet
- Can classify over 1000 different object categories
- Provides much better accuracy for general images
- Automatically used if TensorFlow is available

### Option 2: Custom CIFAR-10 Model
- Custom CNN trained on the CIFAR-10 dataset
- Classifies images into 10 specific categories:
  - Airplane
  - Automobile
  - Bird
  - Cat
  - Deer
  - Dog
  - Frog
  - Horse
  - Ship
  - Truck
- Used as fallback if ResNet50 is not available

## Project Structure

```
├── app.py              # Main Flask application
├── model_training.py   # Script to train the image classifier
├── requirements.txt    # Python dependencies
├── image_classifier.h5 # Pretrained model (created after training)
├── templates/
│   └── index.html      # Main web interface
└── uploads/            # Directory for uploaded images
```

## Model Architecture

### ResNet50 (Recommended)
- 50-layer deep convolutional neural network
- Pre-trained on ImageNet dataset (1000 classes)
- State-of-the-art performance on image classification tasks
- Automatically downloaded on first run

### Custom CNN (Fallback)
- Three convolutional blocks with batch normalization and dropout
- MaxPooling layers for dimensionality reduction
- Fully connected layers for classification
- Softmax activation for multi-class classification

## API Endpoints

- `GET /` - Main web interface
- `POST /predict` - Image classification endpoint
- `GET /health` - Health check endpoint

## Limitations

- For best results with the CIFAR-10 model, upload images containing objects from those 10 classes
- Large images will be resized for processing (224x224 for ResNet50, 32x32 for CIFAR-10)
- Model loading may take a few seconds on first prediction

## Future Improvements

- Implement support for additional image classes
- Add image preprocessing techniques for better accuracy
- Include model fine-tuning capabilities
- Add user authentication and image history tracking
- Support for batch processing multiple images