# GhostGrid Prediction API

FastAPI backend for county-level outage prediction and risk classification.

## Endpoints

- `GET /`
- `GET /health`
- `GET /ready`
- `GET /model-info`
- `POST /predict`

## Local setup

```bash
pip install -r requirements.txt
```

Set the model path:

```bash
export GHOSTGRID_MODEL_PATH=models/ghostgrid_unified_engine.joblib
```

Run:

```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

## Docker deployment

The trained model is not included in the source package.

Set `GHOSTGRID_MODEL_URL` to a direct downloadable URL for the model artifact.
Optionally set `GHOSTGRID_MODEL_SHA256` to verify its integrity.

Build and run:

```bash
docker build -t ghostgrid-api .
docker run -p 8000:8000   -e GHOSTGRID_MODEL_URL="YOUR_MODEL_URL"   ghostgrid-api
```

## Prediction target

The regression model predicts the next recorded outage observation for a county.
It does not predict outages at a fixed future time horizon.

Risk scores are classifier outputs and should not be interpreted as calibrated
real-world probabilities without further calibration.
