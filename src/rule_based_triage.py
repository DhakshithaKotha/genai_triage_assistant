def rule_based_triage(hr, spo2, temp, systolic_bp, diastolic_bp, rr):

   # Simple rule-based triage system.
    # Critical conditions
    if spo2 < 90:
        return "CRITICAL", "Oxygen saturation is critically low"

    if hr > 120 or hr < 50:
        return "CRITICAL", "Heart rate is in a dangerous range"

    if temp > 103:
        return "CRITICAL", "Very high fever detected"

    # High risk conditions
    if spo2 < 94:
        return "HIGH", "Oxygen saturation is below normal"

    if hr > 100:
        return "HIGH", "Elevated heart rate"

    if systolic_bp > 140 or diastolic_bp > 90:
        return "HIGH", "High blood pressure detected"

    if rr > 24:
        return "HIGH", "Breathing rate is too high"

    # Medium risk
    if temp > 100:
        return "MEDIUM", "Fever detected"

    # Low risk
    return "LOW", "Vitals are within normal range"

if __name__ == "__main__":
    triage, reason = rule_based_triage(
        hr=110,
        spo2=89,
        temp=102,
        systolic_bp=145,
        diastolic_bp=90,
        rr=26
    )

    print("Triage Level:", triage)
    print("Reason:", reason)


