from flask import Flask, render_template, request, jsonify
import joblib
import numpy as np
import os

app = Flask(__name__)

# Load the trained model and vectorizer
try:
    model = joblib.load("models/sentiment_model.pkl")
    vectorizer = joblib.load("models/vectorizer.pkl")
    model_loaded = True
except FileNotFoundError:
    model_loaded = False
    print("Warning: Model files not found. Please train the model first.")

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    if not model_loaded:
        return jsonify({'error': 'Model not loaded. Please train the model first.'}), 500
    
    try:
        data = request.get_json()
        text = data.get('text', '')
        
        if not text.strip():
            return jsonify({'error': 'Please provide some text to analyze.'}), 400
        
        # Vectorize the input text
        text_vector = vectorizer.transform([text])
        
        # Make prediction
        prediction = model.predict(text_vector)[0]
        confidence = model.predict_proba(text_vector).max()
        
        # Convert prediction to sentiment label
        sentiment = "Positive" if prediction == 1 else "Negative"
        
        return jsonify({
            'sentiment': sentiment,
            'confidence': float(confidence),
            'text': text
        })
    
    except Exception as e:
        return jsonify({'error': f'Prediction failed: {str(e)}'}), 500

@app.route('/health')
def health():
    return jsonify({'status': 'healthy', 'model_loaded': model_loaded})

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000) 