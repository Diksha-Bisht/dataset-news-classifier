import re

def clean_text(raw_text):
    # Basic text cleaning example
    text = raw_text.lower()
    text = re.sub(r'[^a-z\s]', '', text)
    return text

def tokenize_text(cleaned_text):
    # Split the cleaned text into tokens (words)
    tokens = cleaned_text.split()
    return tokens

def preprocess_text(raw_text):
    # Clean and tokenize the raw text
    cleaned_text = clean_text(raw_text)
    tokens = tokenize_text(cleaned_text)
    return tokens