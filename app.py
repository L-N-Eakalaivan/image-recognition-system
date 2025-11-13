import os
import io

# Try to import required libraries, with fallbacks for when they're not installed
try:
    import cv2
except ImportError:
    cv2 = None
    
try:
    import numpy as np
except ImportError:
    np = None
    
try:
    from tensorflow.keras.models import load_model
    from tensorflow.keras.applications import ResNet50
    from tensorflow.keras.applications.resnet50 import preprocess_input, decode_predictions
    from tensorflow.keras.preprocessing import image as keras_image
except ImportError:
    load_model = None
    ResNet50 = None
    preprocess_input = None
    decode_predictions = None
    keras_image = None
    
try:
    from PIL import Image
except ImportError:
    Image = None

from flask import Flask, request, jsonify, render_template, redirect, url_for

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size

# Create uploads directory if it doesn't exist
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

# Load pre-trained model (we'll create this later)
model = None
model_loaded = False
model_type = None

try:
    if ResNet50:
        # Load a pre-trained ResNet50 model with ImageNet weights
        model = ResNet50(weights='imagenet')
        model_loaded = True
        model_type = 'ResNet50'
        print("ResNet50 model loaded successfully")
    else:
        # Fallback to our custom model
        if load_model:
            model = load_model('image_classifier.h5')
            model_loaded = True
            model_type = 'Custom'
            print("Custom model loaded successfully")
        else:
            print("No model available")
except Exception as e:
    print(f"Could not load model: {e}")
    model = None
    model_loaded = False
    model_type = None

def preprocess_image_for_resnet(image_path):
    """Preprocess the image for ResNet50 prediction"""
    if not keras_image or not np or not preprocess_input:
        raise Exception("Required libraries for ResNet50 not installed")
        
    # Load image with target size for ResNet50 (224x224)
    img = keras_image.load_img(image_path, target_size=(224, 224))
    img_array = keras_image.img_to_array(img)
    img_array = np.expand_dims(img_array, axis=0)
    img_array = preprocess_input(img_array)
    return img_array

def preprocess_image_for_custom(image_path):
    """Preprocess the image for our custom model prediction"""
    # Check if required libraries are available
    if not cv2 or not np:
        raise Exception("Required libraries (cv2, numpy) not installed")
        
    # Read image using OpenCV
    img = cv2.imread(image_path)
    
    # Check if image was loaded successfully
    if img is None:
        raise Exception("Could not load image. File may be corrupted or unsupported format.")
        
    # Convert BGR to RGB
    img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    # Resize to model input size (32x32 for CIFAR-10)
    img = cv2.resize(img, (32, 32))
    # Normalize pixel values
    img = img.astype('float32') / 255.0
    # Add batch dimension
    img = np.expand_dims(img, axis=0)
    return img

@app.route('/')
def index():
    """Render the main page"""
    return render_template('index.html', model_loaded=model_loaded)

@app.route('/predict', methods=['POST'])
def predict():
    """Handle image upload and prediction"""
    if 'file' not in request.files:
        return jsonify({'error': 'No file provided'}), 400
    
    file = request.files['file']
    
    if file.filename == '':
        return jsonify({'error': 'No file selected'}), 400
    
    if file:
        # Save the uploaded file
        if file.filename:
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
            file.save(filepath)
        else:
            return jsonify({'error': 'Invalid filename'}), 400
        
        try:
            # Check if file was saved successfully and exists
            if not os.path.exists(filepath):
                return jsonify({'error': 'File was not saved successfully'}), 500
                
            # Check file size
            if os.path.getsize(filepath) == 0:
                os.remove(filepath)
                return jsonify({'error': 'Uploaded file is empty'}), 400
            
            # Check which model we're using and preprocess accordingly
            if model_loaded and model:
                print(f"Using model type: {model_type}")
                if model_type == 'ResNet50':
                    # Use ResNet50 preprocessing (224x224)
                    processed_img = preprocess_image_for_resnet(filepath)
                    predictions = model.predict(processed_img)
                    decoded_predictions = decode_predictions(predictions, top=5)[0]
                    
                    # Format predictions for response
                    result_predictions = {}
                    for pred in decoded_predictions:
                        result_predictions[pred[1]] = float(pred[2])
                    
                    # Get top prediction
                    top_prediction = decoded_predictions[0]
                    prediction_label = top_prediction[1]
                    confidence = float(top_prediction[2])
                elif model_type == 'Custom':
                    # Use custom model preprocessing (32x32)
                    processed_img = preprocess_image_for_custom(filepath)
                    predictions = model.predict(processed_img)
                    
                    # CIFAR-10 class labels
                    CLASS_LABELS = [
                        'airplane', 'automobile', 'bird', 'cat', 'deer',
                        'dog', 'frog', 'horse', 'ship', 'truck'
                    ]
                    
                    predicted_class = np.argmax(predictions, axis=1)[0]
                    confidence = float(np.max(predictions))
                    prediction_label = CLASS_LABELS[predicted_class]
                    
                    # Format all predictions
                    result_predictions = {label: float(pred) for label, pred in zip(CLASS_LABELS, predictions[0])}
                else:
                    # Fallback - try to determine model type
                    try:
                        # Try ResNet50 approach first
                        processed_img = preprocess_image_for_resnet(filepath)
                        predictions = model.predict(processed_img)
                        decoded_predictions = decode_predictions(predictions, top=5)[0]
                        
                        # Format predictions for response
                        result_predictions = {}
                        for pred in decoded_predictions:
                            result_predictions[pred[1]] = float(pred[2])
                        
                        # Get top prediction
                        top_prediction = decoded_predictions[0]
                        prediction_label = top_prediction[1]
                        confidence = float(top_prediction[2])
                    except Exception as resnet_error:
                        try:
                            # Try custom model approach
                            processed_img = preprocess_image_for_custom(filepath)
                            predictions = model.predict(processed_img)
                            
                            # CIFAR-10 class labels
                            CLASS_LABELS = [
                                'airplane', 'automobile', 'bird', 'cat', 'deer',
                                'dog', 'frog', 'horse', 'ship', 'truck'
                            ]
                            
                            predicted_class = np.argmax(predictions, axis=1)[0]
                            confidence = float(np.max(predictions))
                            prediction_label = CLASS_LABELS[predicted_class]
                            
                            # Format all predictions
                            result_predictions = {label: float(pred) for label, pred in zip(CLASS_LABELS, predictions[0])}
                        except Exception as custom_error:
                            raise Exception(f"Could not process image with either model: ResNet50 error: {resnet_error}, Custom error: {custom_error}")
                
                # Clean up the uploaded file
                os.remove(filepath)
                
                return jsonify({
                    'prediction': prediction_label,
                    'confidence': confidence,
                    'predictions': result_predictions
                })
            else:
                # Clean up the uploaded file
                os.remove(filepath)
                return jsonify({'error': 'Model not loaded or required libraries missing'}), 500
                
        except Exception as e:
            # Clean up the uploaded file
            if os.path.exists(filepath):
                os.remove(filepath)
            return jsonify({'error': str(e)}), 500
    
    return jsonify({'error': 'Invalid file'}), 400

@app.route('/health')
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'model_loaded': model_loaded,
        'model_type': model_type,
        'dependencies': {
            'cv2': cv2 is not None,
            'numpy': np is not None,
            'tensorflow': load_model is not None,
            'PIL': Image is not None,
            'ResNet50': ResNet50 is not None
        }
    })

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)