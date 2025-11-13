# Image Recognition System

## Project Overview

This project implements an image recognition system with the following components:

1. A deep learning model for image classification using TensorFlow/Keras
2. OpenCV integration for image processing
3. A Flask web application with a user-friendly interface
4. Real-time prediction capabilities

## Project Structure

```
├── app.py              # Main Flask application
├── setup.py            # Project setup script
├── create_model.py     # Model creation script
├── model_training.py   # Full model training script
├── requirements.txt    # Python dependencies
├── README.md           # Project documentation
├── templates/
│   └── index.html      # Main web interface
├── uploads/            # Directory for uploaded images (created automatically)
└── image_classifier.h5 # Trained model (created during setup)
```

## Getting Started

### Prerequisites

- Python 3.7 or higher
- pip (Python package installer)

### Installation Steps

1. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Run Setup Script**:
   ```bash
   python setup.py
   ```

3. **Start the Application**:
   ```bash
   python app.py
   ```

4. **Access the Application**:
   Open your web browser and navigate to `http://localhost:5000`

## Features

### Web Interface
- Drag and drop image upload
- File browsing capability
- Real-time prediction display
- Confidence visualization with progress bars
- Responsive design for all device sizes

### Backend Functionality
- Image preprocessing with OpenCV
- Deep learning model inference
- RESTful API for predictions
- Error handling and validation

### Model Capabilities
- Classifies images into 10 categories:
  * Airplane
  * Automobile
  * Bird
  * Cat
  * Deer
  * Dog
  * Frog
  * Horse
  * Ship
  * Truck
- Built with Convolutional Neural Networks
- Optimized for 32x32 pixel images

## API Endpoints

- `GET /` - Main web interface
- `POST /predict` - Image classification endpoint
  * Accepts multipart form data with 'file' field
  * Returns JSON with prediction and confidence scores
- `GET /health` - Health check endpoint

## Customization

To train your own model with better accuracy:

1. Run the full training script:
   ```bash
   python model_training.py
   ```

2. This will create a new `image_classifier.h5` file with improved accuracy

## Technical Details

### Model Architecture
The CNN model consists of:
- Three convolutional layers with ReLU activation
- MaxPooling layers for dimensionality reduction
- Dropout layers for regularization
- Fully connected layers for classification
- Softmax activation for multi-class output

### Image Processing Pipeline
1. Images are resized to 32x32 pixels
2. Color space conversion from BGR to RGB
3. Pixel value normalization to [0,1] range
4. Batch dimension addition for model input

## Troubleshooting

### Common Issues

1. **ModuleNotFoundError**: Ensure all dependencies are installed with `pip install -r requirements.txt`

2. **CUDA Errors**: If you have a GPU, you might see CUDA-related warnings. These can be ignored for CPU execution.

3. **Port Already in Use**: If port 5000 is occupied, the app will automatically use another port.

### Performance Considerations

- First prediction may be slower due to model loading
- Subsequent predictions are faster due to caching
- Large images are automatically resized to 32x32 pixels

## Future Enhancements

1. Support for additional image classes
2. Model fine-tuning capabilities
3. User authentication and image history
4. Batch processing for multiple images
5. Mobile-responsive enhancements
6. Model comparison features