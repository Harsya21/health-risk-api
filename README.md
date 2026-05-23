# Health Risk Prediction API

Machine Learning API untuk prediksi risiko kesehatan berbasis lifestyle dan medical indicators menggunakan Random Forest Classifier.

## Features

* Health risk prediction
* REST API menggunakan FastAPI
* JSON request & response
* Swagger API documentation

---

# Tech Stack

* Python
* FastAPI
* Scikit-learn
* Random Forest
* Joblib

---

# Setup Project

## 1. Clone Project

```bash
git clone <repository-url>
```

## 2. Masuk ke Folder Project

```bash
cd health-risk-api
```

## 3. Buat Virtual Environment

### Windows

```bash
python -m venv venv
```

## 4. Activate Virtual Environment

### CMD

```bash
venv\Scripts\activate
```

### PowerShell

```bash
.\venv\Scripts\Activate.ps1
```

## 5. Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Run API

```bash
uvicorn app.main:app --reload
```

API akan berjalan di:

```text
http://127.0.0.1:8000
```

Swagger Documentation:

```text
http://127.0.0.1:8000/docs
```

---

# API Endpoint

## POST `/predict`

### Request Body

```json
{
  "age": 24,
  "gender": 1,
  "bmi": 31.2,
  "daily_steps": 2000,
  "sleep_hours": 5,
  "water_intake_l": 1.5,
  "calories_consumed": 3200,
  "smoker": 1,
  "alcohol": 1,
  "resting_hr": 95,
  "systolic_bp": 145,
  "diastolic_bp": 95,
  "cholesterol": 260,
  "family_history": 1
}
```

---

# Example Response

```json
{
  "risk_level": "High Risk",
  "prediction_class": 2,
  "probability": {
    "low": 0.0018,
    "medium": 0.0392,
    "high": 0.9588
  }
}
```

---

# Model Information

* Model: Random Forest Classifier
* Output Classes:

  * 0 = Low Risk
  * 1 = Medium Risk
  * 2 = High Risk

---

# Notes

* Model file berada di:

  ```text
  app/model/health_risk_model_final.pkl
  ```

* API menggunakan 14 input features sesuai training model.
