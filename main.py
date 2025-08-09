import pandas as pd
import re
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, confusion_matrix
import joblib

# 1. Load and clean dataset
df = pd.read_csv('news_bias_dataset_20250731_0042.csv')
df.dropna(subset=["content"], inplace=True)

def clean_text(text):
    text = re.sub(r'[^\w\s]', '', text)           # Remove punctuation
    text = re.sub(r'[^\x00-\x7F]+', '', text)      # Remove non-ASCII
    return text

df['content'] = df['content'].apply(clean_text)

# 2. Vectorization
vectorizer = TfidfVectorizer(
    stop_words='english',
    max_features=5000,
    ngram_range=(1, 2),
    lowercase=True
)

X = vectorizer.fit_transform(df['content'])
y = df['bias']

# 3. Train-test split (with stratification)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# 4. Train Logistic Regression model
clf = LogisticRegression(max_iter=1000)
clf.fit(X_train, y_train)

# 5. Evaluate
y_pred = clf.predict(X_test)

print("📊 Classification Report:")
print(classification_report(y_test, y_pred))

print("🔢 Confusion Matrix:")
print(confusion_matrix(y_test, y_pred))

# 6. Save model + vectorizer
joblib.dump(clf, 'bias_model.joblib')
joblib.dump(vectorizer, 'vectorizer.joblib')
print("✅ Model and vectorizer saved.")
# 7. Save labeled dataset
df.to_csv('labeled_news.csv', index=False)  