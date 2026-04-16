import joblib
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.ensemble import RandomForestClassifier
from sklearn.pipeline import Pipeline

# Training data: emails and labels (1 = phishing, 0 = legitimate)
training_texts = [
    "urgent verify account now",
    "dear user verify immediately",
    "confirm password immediately",
    "account suspended click here",
    "verify now or lose access",
    "unusual activity detected",
    "update payment information",
    "hello valued customer verify",
    "urgent security alert",
    "click here to confirm",
    "your account will be closed",
    "verify identity now",
    "dear customer confirm email",
    "suspicious activity detected",
    "re-activate account immediately",
    "welcome to our service",
    "thank you for your purchase",
    "order confirmation details",
    "shipping confirmation",
    "thank you for subscribing",
    "welcome aboard",
    "here is your receipt",
    "order shipped successfully",
    "your password has been changed",
    "subscription confirmed",
    "thanks for contacting us",
    "we received your request",
    "your account is active",
    "thank you for registering",
    "welcome to our platform",
    "confirm your subscription",
    "verify your email address",
    "complete your profile",
    "activate your account",
    "finalize your registration",
    "urgent action required",
    "immediate attention needed",
    "verify payment method",
    "update billing information",
    "confirm identity verification",
]

training_labels = [
    1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1,
    0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
    1, 1, 1, 1, 1, 0, 0, 0, 0, 0,
]

model = Pipeline([
    ('tfidf', TfidfVectorizer(lowercase=True, stop_words='english', max_features=100)),
    ('classifier', RandomForestClassifier(n_estimators=50, random_state=42, max_depth=10))
])

# Train the model
X_train = np.array(training_texts)
y_train = np.array(training_labels)

print("Training phishing detection model...")
model.fit(X_train, y_train)

joblib.dump(model, 'phishing_model.pkl')
print("Model saved as 'phishing_model.pkl'")

test_texts = [
    "urgent verify account now",
    "thank you for your order",
    "confirm payment immediately",
    "welcome to our service"
]
predictions = model.predict(test_texts)
probabilities = model.predict_proba(test_texts)

print("\nTest Results:")
for text, pred, prob in zip(test_texts, predictions, probabilities):
    risk = "PHISHING" if pred == 1 else "LEGITIMATE"
    confidence = prob[pred] * 100
    print(f"Text: '{text}' -> {risk} (confidence: {confidence:.1f}%)")
