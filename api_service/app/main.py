
import joblib
import pandas as pd

from fastapi import FastAPI, HTTPException
from app.config import MODEL_PATH, API_VERSION
from app.schemas import OutageFeatures

app = FastAPI(
    title="GhostGrid Prediction API",
    description="County-level outage prediction and risk classification",
    version=API_VERSION
)

engine = joblib.load(MODEL_PATH)

@app.get("/")
def root():
    return {
        "project": "GhostGrid",
        "status": "running",
        "version": API_VERSION
    }

@app.get("/health")
def health():
    return {"status": "healthy", "model_loaded": engine is not None}

@app.get("/ready")
def ready():
    return {
        "ready": engine is not None,
        "model_path": MODEL_PATH
    }

@app.get("/model-info")
def model_info():
    return {
        "engine_version": engine.get("engine_version"),
        "prediction_type": engine.get("prediction_type"),
        "regression_features": engine["regression_features"],
        "risk_features": engine["risk_features"],
        "risk_labels": engine["risk_labels"]
    }

@app.post("/predict")
def predict_outage(payload: OutageFeatures):
    try:
        data = payload.model_dump()
        fips = data.pop("fips", None)

        X_reg = pd.DataFrame([{
            feature: data[feature]
            for feature in engine["regression_features"]
        }])

        X_risk = pd.DataFrame([{
            feature: data[feature]
            for feature in engine["risk_features"]
        }])

        predicted_outage = float(
            engine["regression_model"].predict(X_reg)[0]
        )

        risk_model = engine["risk_classifier"]
        risk_prediction = str(risk_model.predict(X_risk)[0])
        probabilities = risk_model.predict_proba(X_risk)[0]

        return {
            "fips": fips,
            "predicted_next_record_outage": max(0.0, predicted_outage),
            "risk_level": risk_prediction,
            "risk_scores": {
                str(label): float(score)
                for label, score in zip(risk_model.classes_, probabilities)
            },
            "prediction_type": engine["prediction_type"],
            "forecast_horizon": "Variable; not a fixed time horizon"
        }

    except Exception as error:
        raise HTTPException(status_code=500, detail=str(error))
