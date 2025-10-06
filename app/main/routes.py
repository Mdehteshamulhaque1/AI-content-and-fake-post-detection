# app/main/routes.py
from flask import Blueprint, render_template, request, jsonify, current_app
from ml_model import predict # type: ignore
from app import db
from app.models import Post

# ✅ Create Blueprint instance (was missing)
main = Blueprint('main', __name__)

@main.route('/')
def index():
    return render_template('index.html')

@main.route('/api/predict', methods=['POST'])
def api_predict():
    data = request.get_json() or {}
    text = data.get('text', '').strip()
    if not text:
        return jsonify({'error': 'No text provided', 'prediction': None, 'confidence': None}), 400

    model = current_app.ml_model
    result = predict(model, text)
    return jsonify(result)

@main.route('/api/save', methods=['POST'])
def api_save():
    data = request.get_json() or {}
    text = data.get('text', '').strip()
    prediction = data.get('prediction')
    confidence = data.get('confidence')

    if not text:
        return jsonify({'error': 'No text provided'}), 400

    post = Post(content=text, prediction=prediction, confidence=confidence)
    db.session.add(post)
    db.session.commit()
    return jsonify({'status': 'ok', 'id': post.id})
