from flask import Flask, request, jsonify
from flask_cors import CORS
import tensorflow as tf
import numpy as np
from PIL import Image, ImageOps

app = Flask(__name__)
CORS(app)

# Model path 
MODEL_PATH = "covid_model (2).h5"
model = tf.keras.models.load_model(MODEL_PATH)

IMG_SIZE = 224  # same as my training

IMG_SIZE = 224

def preprocess_image(image):
    image = image.convert("RGB")  # force 3 channels
    image = ImageOps.pad(image, (IMG_SIZE, IMG_SIZE))
    image = image.resize((IMG_SIZE, IMG_SIZE))
    image = np.array(image) / 255.0
    image = np.expand_dims(image, axis=0)  # (1,224,224,3)
    return image


@app.route("/predict", methods=["POST"])
def predict():
    if "file" not in request.files:
        return jsonify({"error": "No file uploaded"}), 400

    file = request.files["file"]
    image = Image.open(file.stream)  # No need to convert to RGB
    img = preprocess_image(image)
    


    # Predict
    pred = model.predict(img)[0][0]

    # Use threshold 0.5 for COVID+/COVID-
    label = "COVID+" if pred > 0.5 else "COVID-"
    confidence = float(pred if pred > 0.5 else 1 - pred)

    return jsonify({
        "prediction": label,
        "confidence": round(confidence * 100, 2)
    })

if __name__ == "__main__":
    # Runs on localhost:5000
    app.run(debug=True)
