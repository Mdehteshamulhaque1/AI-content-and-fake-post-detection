# app/ml_model.py
import os
import joblib

def load_model(path):
    if not path:
        print("MODEL_PATH not provided.")
        return None
    if not os.path.exists(path):
        print("Model file not found at:", path)
        return None
    try:
        obj = joblib.load(path)
        # expected: {'vectorizer': tfidf, 'model': classifier}
        return obj
    except Exception as e:
        print("Failed to load model:", e)
        return None

def predict(model_obj, text):
    if not model_obj:
        return {'error': 'model not loaded', 'prediction': None, 'confidence': None}
    vectorizer = model_obj.get('vectorizer')
    model = model_obj.get('model')
    if vectorizer is None or model is None:
        return {'error': 'model format invalid', 'prediction': None, 'confidence': None}
    X = vectorizer.transform([text])
    pred = int(model.predict(X)[0])
    conf = None
    if hasattr(model, 'predict_proba'):
        proba = model.predict_proba(X)[0]
        conf = float(max(proba))
    return {'prediction': pred, 'confidence': conf}
