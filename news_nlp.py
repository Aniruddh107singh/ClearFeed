from textblob import TextBlob
import joblib

vectorizer = joblib.load('vectorizer.joblib')
model = joblib.load('bias_model.joblib')

def find_sentiment(text):
    blob = TextBlob(text)
    polarity = blob.sentiment.polarity
    if polarity > 0.1:
        sentiment = "Positive"
    elif polarity < -0.1:
        sentiment = "Negative"
    else:
        sentiment = "Neutral"
    return sentiment, polarity

def classify_bias(text):
    X = vectorizer.transform([text])
    proba = model.predict_proba(X)[0]
    bias = model.classes_[proba.argmax()]
    confidence = float(proba.max())
    explanation = "Top features contributed to this prediction."
    return bias, confidence, explanation