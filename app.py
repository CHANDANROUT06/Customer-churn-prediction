from flask import Flask, request, jsonify
from utils import predict_churn, retention_action

app = Flask(__name__)

@app.route('/')
def home():
    return "Churn Prediction API Running"

@app.route('/predict', methods=['POST'])
def predict():
    data = request.json['features']
    
    prediction, prob = predict_churn(data)
    action = retention_action(prob)
    
    return jsonify({
        "churn_prediction": int(prediction),
        "probability": float(prob),
        "action": action
    })

if __name__ == "__main__":
    app.run(debug=True)