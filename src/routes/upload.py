def upload_file(text, classifier):
    # Optionally, preprocess text here
    category = classifier.predict(text)
    return category