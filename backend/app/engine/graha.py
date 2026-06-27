GRAHAS = {
    "Sun":     {"osi_layer": 7, "layer_name": "Application",  "game_force": "Compute power",    "boost": "L7 speed +30%",  "weakness": "overheating"},
    "Moon":    {"osi_layer": 6, "layer_name": "Presentation", "game_force": "Data flow",        "boost": "L6 clarity +25%","weakness": "instability"},
    "Mars":    {"osi_layer": 4, "layer_name": "Transport",    "game_force": "Firewall strength","boost": "L4 defense +40%","weakness": "aggression"},
    "Mercury": {"osi_layer": 3, "layer_name": "Network",      "game_force": "Packet speed",     "boost": "L3 routing +35%","weakness": "overload"},
    "Jupiter": {"osi_layer": 5, "layer_name": "Session",      "game_force": "Scaling power",    "boost": "L5 scale +50%",  "weakness": "overexpansion"},
    "Venus":   {"osi_layer": 1, "layer_name": "Physical",     "game_force": "UI bandwidth",     "boost": "L1 signal +20%", "weakness": "distraction"},
    "Saturn":  {"osi_layer": 2, "layer_name": "Data Link",    "game_force": "Bottleneck control","boost": "L2 stable +20%","weakness": "slowdown"},
    "Rahu":    {"osi_layer": 0, "layer_name": "Shadow Layer", "game_force": "Traffic spike",    "boost": "burst +60%",     "weakness": "unpredictable"},
    "Ketu":    {"osi_layer": 0, "layer_name": "Shadow Layer", "game_force": "Legacy failure",   "boost": "None",           "weakness": "system crash"},
}

DASHA_YEARS = {
    "Ketu": 7, "Venus": 20, "Sun": 6, "Moon": 10,
    "Mars": 7, "Rahu": 18, "Jupiter": 16, "Saturn": 19, "Mercury": 17
}

DASHA_ORDER = ["Ketu","Venus","Sun","Moon","Mars","Rahu","Jupiter","Saturn","Mercury"]

def get_graha_profile(nakshatra_lord: str) -> dict:
    graha = GRAHAS.get(nakshatra_lord, GRAHAS["Mercury"])
    return {
        "ruling_planet": nakshatra_lord,
        "osi_layer": graha["osi_layer"],
        "layer_name": graha["layer_name"],
        "game_force": graha["game_force"],
        "boost": graha["boost"],
        "weakness": graha["weakness"],
    }

def get_starting_era(dasha_lord: str) -> str:
    eras = {
        "Ketu": "Stone Age",
        "Mars": "Roman Era",
        "Venus": "Roman Era",
        "Sun": "Industrial",
        "Moon": "Industrial",
        "Mercury": "Digital",
        "Jupiter": "Digital",
        "Saturn": "Space Age",
        "Rahu": "Space Age",
    }
    return eras.get(dasha_lord, "Digital")
