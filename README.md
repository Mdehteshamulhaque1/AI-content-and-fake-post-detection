# AI Fake Post Detector (Flask + Python)

## Quick start (local)
1. Create virtual env and activate:
   - `python -m venv venv`
   - `source venv/bin/activate` (Linux / macOS) or `venv\Scripts\activate` (Windows)
2. Install:
   - `pip install -r requirements.txt`
3. Train sample model:
   - `python model_build/train_model.py`
4. Create DB tables:
   - `python -c "from app import create_app, db; app = create_app(); \
      with app.app_context(): db.create_all(); print('DB created')"`
5. Run:
   - `python wsgi.py`
6. Visit: `http://127.0.0.1:5000`

## Deploy
- Push to GitHub and use Render/Heroku with start command `gunicorn wsgi:app`.
- Set environment variables `SECRET_KEY`, `DATABASE_URL` (optional), `MODEL_PATH` (optional).
