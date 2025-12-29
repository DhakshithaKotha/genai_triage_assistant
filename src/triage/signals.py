# grounded computer facts

def derive_signals(v: dict) -> dict:
    sbp = float(v["systolic_bp"])
    dbp = float(v["diastolic_bp"])
    hr = float(v["heart_rate"])
    spo2 = float(v["oxygen_saturation"])
    rr = float(v["respiratory_rate"])
    temp = float(v["temperature"])

    pulse_pressure = sbp - dbp
    shock_index = hr / sbp if sbp > 0 else None

    flags = []
    if spo2 < 92: flags.append("LOW_SPO2")
    if sbp < 90: flags.append("HYPOTENSION")
    if hr > 120: flags.append("TACHYCARDIA")
    if rr > 24: flags.append("TACHYPNEA")
    if temp >= 101.3: flags.append("FEVER")
    if shock_index is not None and shock_index >= 0.9: flags.append("ELEVATED_SHOCK_INDEX")

    return {
        "shock_index": round(shock_index, 2) if shock_index is not None else None,
        "pulse_pressure": round(pulse_pressure, 0),
        "flags": flags
    }
