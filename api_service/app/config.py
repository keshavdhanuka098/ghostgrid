import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

MODEL_PATH = os.getenv(
    "GHOSTGRID_MODEL_PATH",
    os.path.join(BASE_DIR, "models", "ghostgrid_unified_engine.joblib")
)

API_VERSION = "1.1.0"
