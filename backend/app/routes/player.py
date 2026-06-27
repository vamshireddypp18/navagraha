from fastapi import APIRouter
from pydantic import BaseModel
from app.engine.destiny import build_destiny_profile

router = APIRouter()

class PlayerInput(BaseModel):
    name: str
    dob: str
    tob: str = "12:00"
    city: str
    lat: float
    lng: float

class CorrectionInput(BaseModel):
    player_id: str
    corrected_nakshatra: str
    reason: str = ""

@router.post("/destiny")
def get_destiny(player: PlayerInput):
    profile = build_destiny_profile(
        player.name, player.dob, player.tob,
        player.city, player.lat, player.lng
    )
    return profile

@router.post("/correct")
def correct_nakshatra(data: CorrectionInput):
    return {
        "status": "correction logged",
        "player_id": data.player_id,
        "corrected_nakshatra": data.corrected_nakshatra,
        "message": "Thank you — your cosmic origin has been refined."
    }
