
import pandas as pd
import joblib
import os
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report

from src.features.feature_engineering import create_features

BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.dirname(os.path.abspath(__file__))
    )
)
DATA_PATH = os.path.join(BASE_DIR, "data", "patient_triage_data.csv")
MODEL_PATH = os.path.join(BASE_DIR, "artifacts", "baseline_model.pkl")

#DATA_PATH = "data/patient_triage_data.csv"
#MODEL_PATH = "artifacts/baseline_model.pkl"

def train_baseline_model():

    # Load synthetic data
    df = pd.read_csv(DATA_PATH)

    # Apply feature engineering
    df = create_features(df)

    # Features used for training
    feature_cols = [
        "oxygen_saturation",
        "heart_rate",
        "respiratory_rate",
        "temperature",
        "systolic_bp",
        "diastolic_bp",
        "shock_index",
        "pulse_pressure"
    ]

    X = df[feature_cols]
    y = df["triage_level"]

    # Train-test split
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    # Baseline model
    model = RandomForestClassifier(
        n_estimators=100,
        random_state=42
    )

    model.fit(X_train, y_train)

    # Evaluation
    y_pred = model.predict(X_test)
    print("\nBaseline ML Model Evaluation")
    print(classification_report(y_test, y_pred))

    # Save model
    os.makedirs("artifacts", exist_ok=True)
    joblib.dump(model, MODEL_PATH)
    print(f"\nModel saved to {MODEL_PATH}")


if __name__ == "__main__":
    train_baseline_model()
