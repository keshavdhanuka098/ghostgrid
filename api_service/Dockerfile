FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app ./app
COPY download_model.py .
COPY start.sh .

RUN mkdir -p /app/models && chmod +x start.sh

ENV PYTHONUNBUFFERED=1
ENV GHOSTGRID_MODEL_PATH=/app/models/ghostgrid_unified_engine.joblib

EXPOSE 8000

CMD ["./start.sh"]
