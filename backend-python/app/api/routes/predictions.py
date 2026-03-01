from fastapi import APIRouter, Depends
from pydantic import BaseModel

router = APIRouter()

class RULPredictionRequest(BaseModel):
    machine_id: str
    component_type: str

class RULPredictionResponse(BaseModel):
    machine_id: str
    component_type: str
    rul_days: int
    confidence: float

@router.post("/rul", response_model=RULPredictionResponse)
async def predict_rul(req: RULPredictionRequest):
    """Predict remaining useful life for a component."""
    return {
        "machine_id": req.machine_id,
        "component_type": req.component_type,
        "rul_days": 30,
        "confidence": 0.85
    }

@router.get("/needle-breakage/{machine_id}")
async def predict_needle_breakage(machine_id: str):
    """Predict needle breakage risk."""
    return {
        "machine_id": machine_id,
        "breakage_risk": 0.15,
        "recommended_replacement_count": 450
    }
