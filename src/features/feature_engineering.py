import pandas as pd
def create_features(df: pd.DataFrame) -> pd.DataFrame :
    # creating clinically meaningful features
    #shock index = heart rate/systolic BP
    df["shock_index"] = df["heart_rate"] / df["systolic_bp"]
    # pulse pressure = systolic BP - diastolic BP
    df["pulse_pressure"] = df["systolic_bp"] - df["diastolic_bp"]
    return df

#local test

if __name__ == "__main__":
    
    df = pd.read_csv("data/patient_triage_data.csv")
    df = create_features(df)
    print(df[["heart_rate","systolic_bp","diastolic_bp","shock_index","pulse_pressure"]].head())