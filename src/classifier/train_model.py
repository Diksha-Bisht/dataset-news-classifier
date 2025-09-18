import os
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import Pipeline
import joblib
from tqdm import tqdm

print("Loading training data...")
train_path = os.path.join(os.path.dirname(__file__), '..', '..', 'dataset-news-classifier', 'train.csv')
df = pd.read_csv(train_path)

print("Combining title and description...")
tqdm.pandas(desc="Combining")
df['text'] = (df['Title'].fillna('') + ' ' + df['Description'].fillna('')).progress_apply(lambda x: x)

X = df['text']
y = df['Class Index']

print("Building model pipeline...")
model = Pipeline([
    ('tfidf', TfidfVectorizer(stop_words='english', max_features=10000)),
    ('clf', MultinomialNB())
])

print("Training model (this may take a moment)...")
model.fit(X, y)
print("Training complete.")

model_path = os.path.join(os.path.dirname(__file__), 'news_model.joblib')
joblib.dump(model, model_path)
print(f"Model trained and saved at {model_path}")