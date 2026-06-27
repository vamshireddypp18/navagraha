from fastapi import APIRouter
from pydantic import BaseModel
from typing import Optional

router = APIRouter()

class TrafficPayload(BaseModel):
    player_id: str
    era: str
    bikes: int = 0
    buses: int = 0
    trains: int = 0
    nakshatra_lord: Optional[str] = "Mercury"

class SignalPayload(BaseModel):
    player_id: str
    spawn_speed: float
    vehicle_ratio: dict
    session_duration: int
    era_reached: str
    oracle_trusted: bool

ERA_CAPACITY = {
    "Stone Age": 10,
    "Roman Era": 30,
    "Industrial": 60,
    "Digital": 85,
    "Space Age": 98
}

@router.post("/traffic")
def spawn_traffic(payload: TrafficPayload):
    weight = payload.bikes * 1 + payload.buses * 50 + payload.trains * 1000
    capacity = ERA_CAPACITY.get(payload.era, 50)
    congestion = min(100, round(weight / max(capacity * 2, 1) * 10))
    return {
        "era": payload.era,
        "total_packets": payload.bikes + payload.buses + payload.trains,
        "congestion_pct": congestion,
        "status": "overloaded" if congestion > 70 else "healthy"
    }

@router.post("/signal")
def log_signal(signal: SignalPayload):
    return {
        "status": "signal logged",
        "player_id": signal.player_id,
        "message": "Behavioral pattern recorded."
    }
