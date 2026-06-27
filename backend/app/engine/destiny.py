from app.engine.nakshatra import compute_destiny
from app.engine.graha import get_graha_profile, get_starting_era, DASHA_ORDER

def build_destiny_profile(name: str, dob: str, tob: str, city: str, lat: float, lng: float) -> dict:
    base = compute_destiny(name, dob, tob, city, lat, lng)
    if "error" in base:
        return base
    lord = base["nakshatra"]["lord"]
    graha = get_graha_profile(lord)
    start_idx = DASHA_ORDER.index(lord) if lord in DASHA_ORDER else 6
    current_dasha = DASHA_ORDER[start_idx % 9]
    starting_era = get_starting_era(current_dasha)
    profile = {
        **base,
        "graha": graha,
        "current_dasha": current_dasha,
        "starting_era": starting_era,
        "oracle_bias": "stable" if lord in ["Jupiter","Moon","Venus"] else "volatile",
        "cosmic_message": f"Your civilization carries the force of {graha['game_force']}. "
                          f"Strength: {graha['boost']}. Guard against: {graha['weakness']}.",
    }
    return profile
