import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report


# Load dataset
df = pd.read_csv(
    r"C:\Users\MADHAVI\Documents\Startup-Ecosystem-Opportunity-Intelligence\data\raw\data.csv"
)

print("Dataset loaded")

# Keep required columns
df = df[['title', 'category']]

# Remove missing values
df = df.dropna()

print("Data after cleaning:")
print(df.shape)


# Input and target
X = df['title']
y = df['category']


# Split data
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)


# Convert text into numbers
vectorizer = TfidfVectorizer(
    max_features=5000
)

X_train = vectorizer.fit_transform(X_train)
X_test = vectorizer.transform(X_test)


# Train model
model = LogisticRegression(max_iter=1000)

model.fit(X_train, y_train)


# Prediction
y_pred = model.predict(X_test)


# Evaluation
accuracy = accuracy_score(y_test, y_pred)

print("Accuracy:", accuracy)

print(classification_report(y_test, y_pred))
import pickle

# Save model
pickle.dump(model, open("startup_category_model.pkl", "wb"))

# Save vectorizer
pickle.dump(vectorizer, open("tfidf_vectorizer.pkl", "wb"))

print("Model saved successfully")