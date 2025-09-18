# News Article Categorizer

This application classifies news articles into categories (World, Sports, Business, Sci/Tech) using a machine learning model trained on the AG News dataset. It provides a user-friendly Streamlit interface for uploading `.txt`, `.pdf`, or `.docx` files and returns the predicted category.

---

## Features

- **Upload** `.txt`, `.pdf`, or `.docx` news articles.
- **Automatic categorization** into: World, Sports, Business, Sci/Tech.
- **Trained on AG News dataset** (using title + description).
- **Model evaluation** script included.

---

## Project Structure

```
news-article-categorizer/
│
├── dataset-news-classifier/
│   ├── train.csv
│   └── test.csv
│
├── src/
│   ├── app.py                # Streamlit app
│   └── classifier/
│       ├── model.py          # Model loader & predictor
│       ├── train_model.py    # Model training script
│       └── test_model.py     # Model evaluation script
│   └── routes/
│       └── upload.py         # File handling logic
│
├── requirements.txt
└── README.md
```

---

## Setup Instructions

### 1. **Install Requirements**

Open a terminal in the project root and run:

```bash
pip install -r requirements.txt
```

### 2. **Train the Model**

Train the model using the provided training data:

```bash
python src/classifier/train_model.py
```

This will create `news_model.joblib` in `src/classifier/`.

### 3. **Test the Model**

Evaluate the trained model on the test set:

```bash
python src/classifier/test_model.py
```

**Sample Output:**
```
Accuracy: 0.8967
              precision    recall  f1-score   support

    Business       0.87      0.85      0.86      1900
    Sci/Tech       0.87      0.87      0.87      1900
      Sports       0.95      0.98      0.96      1900
       World       0.91      0.89      0.90      1900

    accuracy                           0.90      7600
   macro avg       0.90      0.90      0.90      7600
weighted avg       0.90      0.90      0.90      7600
```
*This shows the model achieves about 90% accuracy on the test set.*

### 4. **Run the Streamlit App**

Start the web application:

```bash
streamlit run src/app.py
```

- Open the provided local URL in your browser.
- Upload a `.txt`, `.pdf`, or `.docx` file containing a news article.
- The app will display the predicted category.

---

## Order of Execution

1. **Install dependencies**: `pip install -r requirements.txt`
2. **Train the model**: `python src/classifier/train_model.py`
3. **(Optional) Test the model**: `python src/classifier/test_model.py`
4. **Run the app**: `streamlit run src/app.py`

---

## Notes

- The model uses both the title and description fields for best results.
- You can retrain the model with new data by updating `train.csv` and rerunning the training script.
- The app supports `.txt`, `.pdf`, and `.docx` files for input.

---

## Results

- **Test Accuracy:** ~90%
- **Consistent performance** across all categories.
- **Fast predictions** suitable for real-time use.

---

## Credits

- AG News dataset: [Kaggle AG News Dataset](https://www.kaggle.com/datasets/amananandrai/ag-news-classification-dataset)
- Built with [scikit-learn](https://scikit-learn.org/), [Streamlit](https://streamlit.io/), [pandas](https://pandas.pydata.org/), [tqdm](https://tqdm.github.io/)

---