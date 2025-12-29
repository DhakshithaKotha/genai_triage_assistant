from __future__ import annotations
import pandas as pd
import joblib
from pathlib import Path

from src.features.feature_engineering import create_features

FEATURE_COLS = [
    "oxygen_saturation",
    "heart_rate",
    "respiratory_rate",
    "temperature",
    "systolic_bp",
    "diastolic_bp",
    "shock_index",
    "pulse_pressure",
]

PROJECT_ROOT = Path(__file__).resolve().parents[2]
MODEL_PATH = PROJECT_ROOT / "artifacts" / "baseline_model.pkl"

#MODEL_PATH = Path("artifacts/baseline_model.pkl")

def validate_raw_inputs(df: pd.DataFrame) -> None:
    # These are the raw vitals required before feature engineering
    required_raw = [
        "oxygen_saturation",
        "heart_rate",
        "respiratory_rate",
        "temperature",
        "systolic_bp",
        "diastolic_bp",
    ]
    missing = [c for c in required_raw if c not in df.columns]
    if missing:
        raise ValueError(f"Missing required input columns: {missing}")

    if not df["systolic_bp"].gt(0).all():
        raise ValueError("Invalid systolic_bp (<= 0) found")
    if not df["diastolic_bp"].ge(0).all():
        raise ValueError("Invalid diastolic_bp (< 0) found")

def load_model(model_path: Path = MODEL_PATH):
    if not model_path.exists():
        raise FileNotFoundError(f"Model not found at: {model_path}")
    return joblib.load(model_path)

def predict(df_raw: pd.DataFrame) -> pd.DataFrame:
    df = df_raw.copy()

    # Validate raw inputs first
    validate_raw_inputs(df)

    # Add engineered features
    df = create_features(df)

    # Predict
    model = load_model()
    df["predicted_triage_level"] = model.predict(df[FEATURE_COLS])

    return df
