# app/models.py
from app import db  # relative import for db defined in __init__.py
from datetime import datetime  # built-in Python module

class Post(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    content = db.Column(db.Text, nullable=False)
    prediction = db.Column(db.Integer, nullable=True)  # 0 = real, 1 = fake
    confidence = db.Column(db.Float, nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f"<Post {self.id} pred={self.prediction}>"
