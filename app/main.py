from fastapi import FastAPI
from app.schema import HealthInput
from app.predict import predict_health

app = FastAPI()

risk_map = {
    0: "Low Risk",
    1: "Medium Risk",
    2: "High Risk"
}


@app.get("/")
def home():
    return {
        "message": "Health Risk API Running"
    }


@app.post("/predict")
def predict(data: HealthInput):

    prediction, probability = predict_health(data)

    return {
        "risk_level": risk_map[int(prediction)],
        "prediction_class": int(prediction),

        "probability": {
            "low": float(probability[0]),
            "medium": float(probability[1]),
            "high": float(probability[2])
        }
    }