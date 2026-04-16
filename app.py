from flask import Flask, request, jsonify
from flask_cors import CORS
import joblib
import os
from werkzeug.exceptions import BadRequest

app = Flask(__name__)
CORS(app)

MODEL_PATH = 'phishing_model.pkl'

if not os.path.exists(MODEL_PATH):
    print(f"ERROR: Model file '{MODEL_PATH}' not found!")
    print("Please run 'python train_model.py' first to train the model.")
    model = None
else:
    try:
        model = joblib.load(MODEL_PATH)
        print(f"Model loaded successfully from '{MODEL_PATH}'")
    except Exception as e:
        print(f"Error loading model: {e}")
        model = None


def analyze_content(text):
    if not text or len(text.strip()) < 5:
        return {"risk": "Low", "score": 0, "confidence": 0}
    
    try:
        prediction = model.predict([text])[0]
        probabilities = model.predict_proba([text])[0]
        phishing_prob = probabilities[1] * 100
        if phishing_prob < 50:
            risk = "Low"
        elif phishing_prob < 70:
            risk = "Medium"
        else:
            risk = "High"
        
        return {
            "risk": risk,
            "score": float(phishing_prob),
            "confidence": float(phishing_prob),
            "model": "AI Trained Model (RandomForest)"
        }
    except Exception as e:
        print(f"Error during prediction: {e}")
        return {"risk": "Error", "score": 0, "confidence": 0, "error": str(e)}


@app.route('/api/analyze', methods=['POST'])
def analyze():
    try:
        data = request.get_json()
        
        if not data or 'content' not in data:
            return jsonify({"error": "Missing 'content' field"}), 400
        
        content = data['content']
        
        if not isinstance(content, str):
            return jsonify({"error": "'content' must be a string"}), 400
        
        result = analyze_content(content)
        return jsonify(result)
    
    except BadRequest:
        return jsonify({"error": "Invalid JSON"}), 400
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route('/api/health', methods=['GET'])
def health():
    model_status = "loaded" if model is not None else "not found"
    return jsonify({
        "status": "ok",
        "model_status": model_status
    })


@app.route('/api/batch-analyze', methods=['POST'])
def batch_analyze():
    try:
        data = request.get_json()
        
        if not data or 'texts' not in data:
            return jsonify({"error": "Missing 'texts' field"}), 400
        
        texts = data['texts']
        
        if not isinstance(texts, list):
            return jsonify({"error": "'texts' must be an array"}), 400
        
        results = []
        for text in texts:
            if isinstance(text, str):
                results.append(analyze_content(text))
        
        return jsonify({"results": results})
    
    except BadRequest:
        return jsonify({"error": "Invalid JSON"}), 400
    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == '__main__':
    if model is None:
        print("\n⚠️  WARNING: Model not loaded. The API will not work properly.")
        print("Please train the model first by running: python train_model.py\n")
    
    print("Starting Phishing Detection Server...")
    print("Server running at http://localhost:5000")
    print("API endpoints:")
    print("  POST /api/analyze - Analyze a single text")
    print("  POST /api/batch-analyze - Analyze multiple texts")
    print("  GET /api/health - Health check\n")
    
    app.run(debug=True, port=5000, use_reloader=False)
