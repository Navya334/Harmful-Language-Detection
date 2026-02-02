from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import joblib
import os
import re

# --------------------------------------------------
# App setup
# --------------------------------------------------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

app = Flask(__name__, static_folder="frontend")
CORS(app)

# --------------------------------------------------
# Load model & vectorizer (safe)
# --------------------------------------------------
try:
    model = joblib.load(os.path.join(BASE_DIR, "hate_model.pkl"))
    vectorizer = joblib.load(os.path.join(BASE_DIR, "tfidf_vectorizer.pkl"))
    print("✅ Model & Vectorizer loaded successfully")
except Exception as e:
    print("❌ Error loading model/vectorizer:", e)
    model = None
    vectorizer = None

# --------------------------------------------------
# Text cleaning
# --------------------------------------------------
def clean_text(text):
    text = text.lower()
    text = re.sub(r"[^a-z\s]", "", text)
    return text

# --------------------------------------------------
# Routes
# --------------------------------------------------
@app.route("/")
def home():
    return send_from_directory(app.static_folder, "index.html")

@app.route("/<path:filename>")
def serve_static(filename):
    return send_from_directory(app.static_folder, filename)

@app.route("/predict", methods=["POST"])
def predict():
    try:
        if not model or not vectorizer:
            return jsonify({"error": "Model not loaded"}), 500

        data = request.get_json()
        if not data or "text" not in data:
            return jsonify({"error": "No text provided"}), 400

        text = data["text"]
        cleaned = clean_text(text)

        vector = vectorizer.transform([cleaned])
        prediction = model.predict(vector)[0]

        # Works for BOTH string and numeric models
        label_map = {
            0: "Hate",
            1: "Offensive",
            2: "No Hate"
        }

        final_label = label_map.get(prediction, str(prediction))

        return jsonify({
            "prediction": final_label
        })

    except Exception as e:
        print("❌ Prediction Error:", e)
        return jsonify({"error": "Server error"}), 500

# --------------------------------------------------
# Run
# --------------------------------------------------
if __name__ == "__main__":
    app.run(debug=True)
