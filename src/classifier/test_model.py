import os
import pandas as pd
import joblib
from sklearn.metrics import classification_report, accuracy_score

# Category mapping
CLASS_MAP = {
    "1": "World",
    "2": "Sports",
    "3": "Business",
    "4": "Sci/Tech"
}

# Load test data
test_path = os.path.join(os.path.dirname(__file__), '..', '..', 'dataset-news-classifier', 'test.csv')
df = pd.read_csv(test_path)
df['text'] = df['Title'].fillna('') + ' ' + df['Description'].fillna('')

X_test = df['text']
y_test = df['Class Index'].astype(str)

# Load model
model_path = os.path.join(os.path.dirname(__file__), 'news_model.joblib')
model = joblib.load(model_path)

# Predict
y_pred = model.predict(X_test)
y_pred_str = [CLASS_MAP.get(str(label), str(label)) for label in y_pred]
y_test_str = [CLASS_MAP.get(str(label), str(label)) for label in y_test]

# Evaluate
print("Accuracy:", accuracy_score(y_test_str, y_pred_str))
print(classification_report(y_test_str, y_pred_str))