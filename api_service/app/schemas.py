from pydantic import BaseModel, Field

class OutageFeatures(BaseModel):
    hour: int = Field(ge=0, le=23)
    day_of_week: int = Field(ge=0, le=6)
    month: int = Field(ge=1, le=12)
    day_of_year: int = Field(ge=1, le=366)
    year: int
    is_weekend: int = Field(ge=0, le=1)

    outage_current: float = Field(ge=0)
    outage_max_current: float = Field(ge=0)
    outage_min_current: float = Field(ge=0)
    duration_current: float = Field(ge=0)

    outage_lag_1: float = Field(ge=0)
    outage_lag_2: float = Field(ge=0)
    outage_lag_4: float = Field(ge=0)
    outage_rolling_mean_4: float = Field(ge=0)
    outage_rolling_max_4: float = Field(ge=0)

    fips: str | None = None
