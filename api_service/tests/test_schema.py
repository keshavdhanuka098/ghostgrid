
import pytest
from pydantic import ValidationError
from app.schemas import OutageFeatures

def valid_payload():
    return {
        "hour": 12,
        "day_of_week": 2,
        "month": 6,
        "day_of_year": 150,
        "year": 2023,
        "is_weekend": 0,
        "outage_current": 100.0,
        "outage_max_current": 120.0,
        "outage_min_current": 80.0,
        "duration_current": 2.0,
        "outage_lag_1": 90.0,
        "outage_lag_2": 85.0,
        "outage_lag_4": 75.0,
        "outage_rolling_mean_4": 80.0,
        "outage_rolling_max_4": 100.0,
        "fips": "01001"
    }

def test_valid_payload():
    result = OutageFeatures(**valid_payload())
    assert result.hour == 12

def test_invalid_hour():
    payload = valid_payload()
    payload["hour"] = 25
    with pytest.raises(ValidationError):
        OutageFeatures(**payload)

def test_missing_field():
    payload = valid_payload()
    payload.pop("month")
    with pytest.raises(ValidationError):
        OutageFeatures(**payload)
