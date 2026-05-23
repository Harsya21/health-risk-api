import joblib
import pandas as pd

# load model
model = joblib.load("app/model/health_risk_model_final.pkl")


def predict_health(data):

    features = pd.DataFrame([{
        "age": data.age,
        "gender": data.gender,
        "bmi": data.bmi,
        "daily_steps": data.daily_steps,
        "sleep_hours": data.sleep_hours,
        "water_intake_l": data.water_intake_l,
        "calories_consumed": data.calories_consumed,
        "smoker": data.smoker,
        "alcohol": data.alcohol,
        "resting_hr": data.resting_hr,
        "systolic_bp": data.systolic_bp,
        "diastolic_bp": data.diastolic_bp,
        "cholesterol": data.cholesterol,
        "family_history": data.family_history
    }])

    prediction = model.predict(features)[0]
    probability = model.predict_proba(features)[0]

    return prediction, probability
