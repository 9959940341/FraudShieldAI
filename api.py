from fastapi import FastAPI
import joblib
import re

# Load model and vectorizer
model = joblib.load("scam_model.pkl")
vectorizer = joblib.load("vectorizer.pkl")

# Scam keywords
scam_keywords = [
    "upi", "kyc", "loan", "blocked",
    "otp", "reward", "click", "urgent",
    "account suspended", "verify now"
]

# Create FastAPI app
app = FastAPI(title="FraudShield AI API")

@app.get("/")
def home():
    return {"message": "FraudShield AI API is running"}

@app.get("/predict")
def predict(message: str):

    message_lower = message.lower()

    # ML prediction
    tfidf = vectorizer.transform([message])
    ml_prob = model.predict_proba(tfidf)[0][1]

    # Rule boost
    rule_boost = 0

    for word in scam_keywords:
        if word in message_lower:
            rule_boost += 0.20

    # URL detection
    url_pattern = r'(https?://\S+|www\.\S+)'
    if re.search(url_pattern, message_lower):
        rule_boost += 0.30

    final_risk = min(ml_prob + rule_boost, 1.0)

    # Risk level
    if final_risk < 0.3:
        level = "LOW RISK"
    elif final_risk < 0.6:
        level = "SUSPICIOUS"
    else:
        level = "HIGH RISK (SCAM)"

    return {
        "message": message,
        "ml_probability": round(ml_prob, 2),
        "rule_boost": round(rule_boost, 2),
        "final_risk": round(final_risk, 2),
        "risk_level": level
    }