import streamlit as st
from classifier.model import ArticleClassifier
from routes.upload import upload_file
import PyPDF2
import docx

# Initialize classifier
classifier = ArticleClassifier()

st.title("News Article Categorizer")
st.write("Upload a .txt, .pdf, or .docx file containing a news article to predict its category.")

uploaded_file = st.file_uploader("Choose a file", type=["txt", "pdf", "docx"])

def extract_text(file, filetype):
    if filetype == "txt":
        return file.read().decode('utf-8')
    elif filetype == "pdf":
        reader = PyPDF2.PdfReader(file)
        text = ""
        for page in reader.pages:
            text += page.extract_text() or ""
        return text
    elif filetype == "docx":
        doc = docx.Document(file)
        return "\n".join([para.text for para in doc.paragraphs])
    else:
        return ""

if uploaded_file is not None:
    filetype = uploaded_file.name.split('.')[-1].lower()
    text = extract_text(uploaded_file, filetype)
    if not text.strip():
        st.error("Could not extract text from the uploaded file.")
    else:
        category = upload_file(text, classifier)
        st.success(f"Predicted Category: **{category}**")