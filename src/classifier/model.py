import joblib
import os

CLASS_MAP = {
    "1": "World",
    "2": "Sports",
    "3": "Business",
    "4": "Sci/Tech"
}

class ArticleClassifier:
    def __init__(self):
        model_path = os.path.join(os.path.dirname(__file__), 'news_model.joblib')
        self.model = joblib.load(model_path)

    def predict(self, text):
        pred = str(self.model.predict([text])[0])
        return CLASS_MAP.get(pred, pred)