
const API_BASE_URL = (
  import.meta.env.VITE_GHOSTGRID_API_URL || ""
).replace(/\/+$/, "");

export interface OutageFeatures {
  hour: number;
  day_of_week: number;
  month: number;
  day_of_year: number;
  year: number;
  is_weekend: number;
  outage_current: number;
  outage_max_current: number;
  outage_min_current: number;
  duration_current: number;
  outage_lag_1: number;
  outage_lag_2: number;
  outage_lag_4: number;
  outage_rolling_mean_4: number;
  outage_rolling_max_4: number;
  fips?: string;
}

export interface OutagePrediction {
  fips: string | null;
  predicted_next_record_outage: number;
  risk_level: string;
  risk_scores: Record<string, number>;
  prediction_type: string;
  forecast_horizon: string;
}

async function request<T>(
  path: string,
  options?: RequestInit
): Promise<T> {
  if (!API_BASE_URL) {
    throw new Error("VITE_GHOSTGRID_API_URL is not configured.");
  }

  const response = await fetch(`${API_BASE_URL}${path}`, {
    ...options,
    headers: {
      "Content-Type": "application/json",
      ...options?.headers,
    },
  });

  if (!response.ok) {
    throw new Error(
      `GhostGrid API error: ${response.status} ${await response.text()}`
    );
  }

  return response.json() as Promise<T>;
}

export function checkGhostGridHealth() {
  return request<{ status: string; model_loaded: boolean }>("/health");
}

export function predictOutage(payload: OutageFeatures) {
  return request<OutagePrediction>("/predict", {
    method: "POST",
    body: JSON.stringify(payload),
  });
}
