from flask import Flask, request, jsonify, render_template
from deepface import DeepFace
import base64
import numpy as np
import cv2
from flask_cors import CORS
from poetry import generate_poetry  # Import your poetry generation function

app = Flask(__name__)
CORS(app)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/camera')
def camera():
    return render_template('camera.html')
@app.route('/capture', methods=['POST'])
def capture():
    data = request.get_json()

    if 'image' not in data:
        return jsonify({"error": "No image received"}), 400

    image_data = data['image']

    try:
        # Convert Base64 image to OpenCV format
        img_data = image_data.split(',')[1]  # Remove metadata (data:image/jpeg;base64,)
        img_bytes = base64.b64decode(img_data)
        np_arr = np.frombuffer(img_bytes, np.uint8)
        img = cv2.imdecode(np_arr, cv2.IMREAD_COLOR)

        # Process image with DeepFace (ONLY emotion detection)
        try:
            result = DeepFace.analyze(img, actions=["emotion"], enforce_detection=False)
            emotion = result[0]['dominant_emotion']
            print(f"Detected Emotion: {emotion}")
        except Exception as e:
            print(f"Error in DeepFace analysis: {e}")
            emotion = "neutral"

        # ✅ Only return the detected emotion (NO poetry generation here)
        return jsonify({"emotion": emotion})

    except Exception as e:
        print(f"Error processing image: {e}")
        return jsonify({"error": "Image processing failed"}), 500


@app.route('/generate_poetry_text', methods=['POST'])
def generate_poetry_text():
    data = request.get_json()

    # Log the received data for debugging
    print(f"Received data: {data}")

    if 'emotion' not in data or 'language' not in data:
        return jsonify({"error": "Emotion or language not provided"}), 400
    
    emotion = data['emotion']
    language = data['language']

    # Optional: Validate language (to ensure it's supported)
    supported_languages = ['English', 'Hindi', 'Urdu', 'Telugu']
    if language not in supported_languages:
        return jsonify({"error": "Unsupported language"}), 400

    # Generate poetry based on emotion and language
    poetry = generate_poetry(emotion, language)

    return jsonify({"emotion": emotion, "poetry": poetry})

if __name__ == '__main__':
    app.run(debug=False)
