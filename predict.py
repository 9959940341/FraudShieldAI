import joblib
import re

model = joblib.load("scam_model.pkl")
vectorizer = joblib.load("vectorizer.pkl")

scam_keywords = [
    "upi", "kyc", "loan", "blocked",
    "otp", "reward", "click", "urgent",
    "account suspended", "verify now"
]

print("FraudShield AI - Advanced Engine Running\n")

while True:

    message = input("Enter SMS (or type 'exit' to quit): ")

    if message.lower() == "exit":
        break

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
        print("⚠ Suspicious URL detected")

    final_risk = min(ml_prob + rule_boost, 1.0)

    # Risk level
    if final_risk < 0.3:
        level = "LOW RISK"
    elif final_risk < 0.6:
        level = "SUSPICIOUS"
    else:
        level = "HIGH RISK (SCAM)"

    print(f"\nML Probability: {ml_prob:.2f}")
    print(f"Rule Boost: {rule_boost:.2f}")
    print(f"Final Risk Score: {final_risk:.2f}")
    print(f"Risk Level: {level}\n")