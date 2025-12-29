import random
import pandas as pd
from rule_based_triage import rule_based_triage
def generate_dataset(n=1000):
    data = []
    for _ in range(n):
        hr = random.randint(45, 140)  # Heart Rate
        spo2 = random.randint(85, 100)  # Oxygen Saturation
        temp = round(random.uniform(96, 104), 1)  # Temperature
        systolic_bp = random.randint(85, 180)  # Systolic Blood Pressure
        diastolic_bp = random.randint(55, 110)  # Diastolic Blood Pressure
        rr = random.randint(10, 30)  # Respiratory Rate

        triage_level, reason = rule_based_triage(hr, spo2, temp, systolic_bp, diastolic_bp, rr)

        data.append({
            "heart_rate": hr,
            "oxygen_saturation": spo2,
            "temperature": temp,
            "systolic_bp": systolic_bp,
            "diastolic_bp": diastolic_bp,
            "respiratory_rate": rr,
            "triage_level": triage_level,
            "reason": reason
        })

    return pd.DataFrame(data)
if __name__ == "__main__":
    df = generate_dataset(1000)
    df.to_csv("data/patient_triage_data.csv", index=False)
    print("Synthetic dataset generated :\n")
    print(df.head())
    print(df.shape)