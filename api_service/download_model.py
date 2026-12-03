
import os
import hashlib
import requests

MODEL_PATH = os.getenv(
    "GHOSTGRID_MODEL_PATH",
    "/app/models/ghostgrid_unified_engine.joblib"
)
MODEL_URL = os.getenv("GHOSTGRID_MODEL_URL")
MODEL_TOKEN = os.getenv("GHOSTGRID_MODEL_TOKEN")
EXPECTED_SHA256 = os.getenv("GHOSTGRID_MODEL_SHA256")

if not os.path.exists(MODEL_PATH):
    if not MODEL_URL:
        raise RuntimeError("GHOSTGRID_MODEL_URL is not configured.")

    os.makedirs(os.path.dirname(MODEL_PATH), exist_ok=True)
    temporary_path = MODEL_PATH + ".download"

    headers = {}
    if MODEL_TOKEN:
        headers["Authorization"] = f"Bearer {MODEL_TOKEN}"

    with requests.get(
        MODEL_URL,
        headers=headers,
        stream=True,
        timeout=(30, 600)
    ) as response:
        response.raise_for_status()
        with open(temporary_path, "wb") as file:
            for chunk in response.iter_content(8 * 1024 * 1024):
                if chunk:
                    file.write(chunk)

    if EXPECTED_SHA256:
        digest = hashlib.sha256()
        with open(temporary_path, "rb") as file:
            for chunk in iter(lambda: file.read(8 * 1024 * 1024), b""):
                digest.update(chunk)

        if digest.hexdigest().lower() != EXPECTED_SHA256.lower():
            os.remove(temporary_path)
            raise RuntimeError("Model checksum verification failed.")

    os.replace(temporary_path, MODEL_PATH)

print("Model artifact is ready.")
