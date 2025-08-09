import streamlit as st
import pandas as pd
import joblib
from news_extract import get_content_string
from news_scrape import summarize_article

vectorizer = joblib.load('vectorizer.joblib')
model = joblib.load('bias_model.joblib')

st.title("News Bias Classifier")
url = st.text_input("Paste a news article URL:")

if url:
    content = get_content_string(url)
    summary, _ = summarize_article(url)
    X = vectorizer.transform([summary])
    proba = model.predict_proba(X)[0]
    bias = model.classes_[proba.argmax()]
    st.write(f"**Bias:** {bias} ({proba.max():.2%} confidence)")
    st.write(f"**Summary:** {summary}")

if st.button("Show Bias Distribution"):
    df = pd.read_csv('labeled_news.csv')
    st.bar_chart(df['bias'].value_counts())