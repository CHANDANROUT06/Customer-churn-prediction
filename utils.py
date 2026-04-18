import joblib
import numpy as np

model = joblib.load("model/churn_model.pkl")

def predict_churn(data):
    prediction = model.predict([data])[0]
    prob = model.predict_proba([data])[0][1]
    return prediction, prob


def retention_action(prob):
    if prob > 0.7:
        return "🔥 High Risk: Trigger support call + discount offer"
    elif prob > 0.4:
        return "⚠️ Medium Risk: Send reminder email"
    else:
        return "✅ Low Risk: No action"