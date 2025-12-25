from fastapi import FastAPI
from pydantic import BaseModel
import numpy as np
import joblib

app = FastAPI()

model = joblib.load("diabetes_model.pkl")
scaler = joblib.load("scaler_svm.pkl")

class PatientInput(BaseModel):
    pregnancies: int
    glucose: float
    bp: float
    skin: float
    insulin: float
    bmi: float
    dpf: float
    age: int

@app.post("/predict")
def predict(data: PatientInput):
    input_data = np.array([[
        data.pregnancies,
        data.glucose,
        data.bp,
        data.skin,
        data.insulin,
        data.bmi,
        data.dpf,
        data.age
    ]])

    input_std = scaler.transform(input_data)
    prediction = int(model.predict(input_std)[0])

    try:
        prob = model.predict_proba(input_std)[0]
        prob_negative = prob[0] * 100
        prob_positive = prob[1] * 100
    except:
        prob_positive = 100 if prediction == 1 else 0
        prob_negative = 100 - prob_positive

    return {
        "prediction": prediction,
        "prob_diabetic": round(prob_positive, 2),
        "prob_nondiabetic": round(prob_negative, 2)
    } 