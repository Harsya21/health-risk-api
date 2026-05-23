import joblib

model = joblib.load("app/model/health_risk_model_final.pkl")

print("Jumlah feature:")
print(len(model.feature_names_in_))

print("\nNama feature:")
print(model.feature_names_in_)