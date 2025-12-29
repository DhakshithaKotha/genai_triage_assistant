def build_explanation(triage_level: str, vitals: dict, signals: dict) -> str:
    spo2 = vitals["oxygen_saturation"]
    hr = vitals["heart_rate"]
    rr = vitals["respiratory_rate"]
    temp = vitals["temperature"]
    sbp = vitals["systolic_bp"]
    dbp = vitals["diastolic_bp"]

    shock_index = signals.get("shock_index")
    pulse_pressure = signals.get("pulse_pressure")
    flags = signals.get("flags", [])

    # Explanation 
    lines = []
    lines.append(
        f"The model predicted triage level **{triage_level}** based on the provided vital signs."
    )

    if flags:
        lines.append(f"Key risk indicators detected: {', '.join(flags)}.")

    #  grounded numeric sentence
    lines.append(
        f"Vitals snapshot: SpO₂={spo2}, HR={hr}, RR={rr}, Temp={temp}°F, BP={sbp}/{dbp}; "
        f"derived shock_index={shock_index}, pulse_pressure={pulse_pressure}."
    )

    return " ".join(lines)


def build_next_actions(flags: list[str]) -> list[str]:
    # Safe workflow actions
    actions = [
        "Re-check vital signs within 5–10 minutes",
        "Ensure continuous monitoring where available",
        "Escalate to clinician per protocol if the patient worsens",
    ]

    if "LOW_SPO2" in flags:
        actions.append("Assess airway/breathing and apply oxygen per protocol if indicated")
    if "HYPOTENSION" in flags or "ELEVATED_SHOCK_INDEX" in flags:
        actions.append("Repeat BP measurement promptly and escalate urgently per protocol")
    if "TACHYCARDIA" in flags:
        actions.append("Assess for pain/anxiety/bleeding indicators per workflow and escalate if persistent")
    if "FEVER" in flags:
        actions.append("Consider infection screening steps per protocol (e.g., labs)")

    # Remove duplicates
    deduped = list(dict.fromkeys(actions))
    return deduped[:5]
