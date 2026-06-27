from fastapi import APIRouter
from pydantic import BaseModel
from typing import Optional

router = APIRouter()

class OracleRequest(BaseModel):
    player_id: str
    era: str
    bikes: int = 0
    buses: int = 0
    trains: int = 0
    nakshatra: Optional[str] = "Hasta"
    lord: Optional[str] = "Moon"
    oracle_bias: Optional[str] = "stable"

ERA_CAPACITY = {
    "Stone Age": 10, "Roman Era": 30,
    "Industrial": 60, "Digital": 85, "Space Age": 98
}

ORACLE_VOICES = {
    "Savitar":      "The craftsman's eye sees all — precision is your shield.",
    "Brahma":       "From creation springs growth — nurture your foundation.",
    "Vishwakarma":  "The architect builds what others cannot imagine.",
    "Vishnu":       "The preserver endures — listen before you act.",
    "Indra":        "The storm king strikes fast — but fast cuts both ways.",
    "Agni":         "Fire purifies — burn the inefficient, keep the pure.",
    "Vayu":         "The wind finds every crack — adapt or break.",
    "Yama":         "What is built must also end — know when to evolve.",
    "Rudra":        "Destruction precedes transformation — embrace the reset.",
}

@router.post("/predict")
def oracle_predict(req: OracleRequest):
    weight = req.bikes * 1 + req.buses * 3 + req.trains * 20
    capacity = ERA_CAPACITY.get(req.era, 50)
    score = capacity - weight

    if req.oracle_bias == "stable":
        score += 10
    elif req.oracle_bias == "volatile":
        score -= 10

    if score > 20:
        verdict = "evolve"
        message = f"Your civilization advances. {req.lord} empowers your network."
    elif score > 0:
        verdict = "borderline"
        message = f"Balance is fragile. Reduce load on your weakest layer."
    else:
        verdict = "collapse"
        message = f"Network overload detected. Your era cannot sustain this traffic."

    from app.engine.graha import GRAHAS
    deity = "Savitar"
    if req.nakshatra in ["Hasta"]:
        deity = "Savitar"
    elif req.nakshatra in ["Rohini"]:
        deity = "Brahma"
    elif req.nakshatra in ["Chitra"]:
        deity = "Vishwakarma"

    voice = ORACLE_VOICES.get(deity, "The cosmos watches. Choose wisely.")

    return {
        "verdict": verdict,
        "message": message,
        "oracle_voice": voice,
        "deity": deity,
        "score": round(score, 2),
        "nakshatra": req.nakshatra,
    }
