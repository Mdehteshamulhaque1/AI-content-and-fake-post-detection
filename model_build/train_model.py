# model_build/train_model.py
import os
import joblib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

# Example toy data - replace with your labeled dataset
texts = [
    "breaking: celebrity died in accident",   # fake-like
    "i had pancakes this morning and it was good",  # real-like
    "get rich quick with this one trick",    # fake-like
    "my visit to the local market today",    # real-like
]
labels = [1, 0, 1, 0]  # 1 = fake, 0 = real

def main():
    basedir = os.path.abspath(os.path.dirname(__file__))
    project_root = os.path.abspath(os.path.join(basedir, ".."))
    model_dir = os.path.join(project_root, "model")
    os.makedirs(model_dir, exist_ok=True)

    vectorizer = TfidfVectorizer(max_features=5000, ngram_range=(1,2))
    X = vectorizer.fit_transform(texts)

    model = LogisticRegression(max_iter=1000)
    model.fit(X, labels)

    save_obj = {'vectorizer': vectorizer, 'model': model}
    out_path = os.path.join(model_dir, "model.pkl")
    joblib.dump(save_obj, out_path)
    print("Saved model to:", out_path)

if __name__ == "__main__":
    main()
