from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
import pandas as pd
import json
from datetime import datetime
from pathlib import Path
from typing import List, Dict
from src.models.predict import predict
from src.triage.signals import derive_signals
from src.genai.template_explainer import build_explanation, build_next_actions


app = FastAPI(title="AI Triage Service")

class Vitals(BaseModel):
    oxygen_saturation: float = Field(..., ge=50, le = 100)
    heart_rate: float = Field(..., ge=20, le = 250)
    respiratory_rate: float = Field(..., ge=5, le = 60)
    temperature: float = Field(..., ge=90, le = 110)
    systolic_bp: float = Field(..., ge=50, le = 250)
    diastolic_bp: float = Field(..., ge=30, le = 150)


class ExplainRequest(BaseModel):
    vitals: Vitals
class ExplainResponse(BaseModel):
    triage_level: str
    explanation: str
    next_actions: List[str]
    risk_flags: List[str]
    derived_features: Dict
    

@app.post("/predict")
def predict_triage(v: Vitals):
    try:

        df = pd.DataFrame([v.model_dump()])
        out = predict(df)
        log_path = Path("artifacts") / "api_logs.jsonl"
        log_path.parent.mkdir(parents=True,exist_ok=True)
        log_entry = {
            "timestamp": datetime.utcnow().isoformat(),
            "endpoint": "/predict",
            "input": v.model_dump(),
            "prediction":out["predicted_triage_level"].iloc[0]
        }
        with open(log_path, "a", encoding = "utf-8") as f:
            f.write(json.dumps(log_entry) + "\n")
        return {"predicted_triage_level": out["predicted_triage_level"].iloc[0]}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"{type(e).__name__}: {str(e)}")

@app.get("/health") 
def health():
    return {"status": "ok"}

@app.post("/explain", response_model=ExplainResponse)
def explain(req: ExplainRequest):
    vitals = req.vitals.model_dump()
    
    # ML triage prediction
    df = pd.DataFrame([vitals])
    out = predict(df)
    triage_level = str(out["predicted_triage_level"].iloc[0])
    
    # grounded signals
    signals = derive_signals(vitals)
    
    # genai explanation + actions
    explanation = build_explanation(triage_level, vitals, signals)
    next_actions = build_next_actions(signals["flags"])
    return ExplainResponse(
        triage_level=triage_level,
        explanation=explanation,
        next_actions=next_actions,
        risk_flags=signals["flags"],
        derived_features={
            "shock_index": signals["shock_index"],
            "pulse_pressure": signals["pulse_pressure"]
        }
    )