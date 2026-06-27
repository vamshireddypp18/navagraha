import ephem
import pytz
from datetime import datetime
from timezonefinder import TimezoneFinder

NAKSHATRAS = [
    {"index": 0,  "name": "Ashwini",       "lord": "Ketu",    "deity": "Ashwini Kumaras", "trait": "swift pioneer",      "start": 0.0},
    {"index": 1,  "name": "Bharani",        "lord": "Venus",   "deity": "Yama",            "trait": "fierce creator",     "start": 13.333},
    {"index": 2,  "name": "Krittika",       "lord": "Sun",     "deity": "Agni",            "trait": "sharp purifier",     "start": 26.666},
    {"index": 3,  "name": "Rohini",         "lord": "Moon",    "deity": "Brahma",          "trait": "steady grower",      "start": 40.0},
    {"index": 4,  "name": "Mrigashira",     "lord": "Mars",    "deity": "Soma",            "trait": "gentle seeker",      "start": 53.333},
    {"index": 5,  "name": "Ardra",          "lord": "Rahu",    "deity": "Rudra",           "trait": "storm breaker",      "start": 66.666},
    {"index": 6,  "name": "Punarvasu",      "lord": "Jupiter", "deity": "Aditi",           "trait": "restorer of light",  "start": 80.0},
    {"index": 7,  "name": "Pushya",         "lord": "Saturn",  "deity": "Brihaspati",      "trait": "nourishing builder", "start": 93.333},
    {"index": 8,  "name": "Ashlesha",       "lord": "Mercury", "deity": "Nagas",           "trait": "sharp strategist",   "start": 106.666},
    {"index": 9,  "name": "Magha",          "lord": "Ketu",    "deity": "Pitrs",           "trait": "royal ancestor",     "start": 120.0},
    {"index": 10, "name": "Purva Phalguni", "lord": "Venus",   "deity": "Bhaga",           "trait": "joyful creator",     "start": 133.333},
    {"index": 11, "name": "Uttara Phalguni","lord": "Sun",     "deity": "Aryaman",         "trait": "loyal leader",       "start": 146.666},
    {"index": 12, "name": "Hasta",          "lord": "Moon",    "deity": "Savitar",         "trait": "precision craftsman","start": 160.0},
    {"index": 13, "name": "Chitra",         "lord": "Mars",    "deity": "Vishwakarma",     "trait": "brilliant architect","start": 173.333},
    {"index": 14, "name": "Swati",          "lord": "Rahu",    "deity": "Vayu",            "trait": "independent wind",   "start": 186.666},
    {"index": 15, "name": "Vishakha",       "lord": "Jupiter", "deity": "Indragni",        "trait": "purposeful achiever","start": 200.0},
    {"index": 16, "name": "Anuradha",       "lord": "Saturn",  "deity": "Mitra",           "trait": "devoted friend",     "start": 213.333},
    {"index": 17, "name": "Jyeshtha",       "lord": "Mercury", "deity": "Indra",           "trait": "chief protector",    "start": 226.666},
    {"index": 18, "name": "Mula",           "lord": "Ketu",    "deity": "Nirriti",         "trait": "root destroyer",     "start": 240.0},
    {"index": 19, "name": "Purva Ashadha",  "lord": "Venus",   "deity": "Apas",            "trait": "invincible force",   "start": 253.333},
    {"index": 20, "name": "Uttara Ashadha", "lord": "Sun",     "deity": "Vishwadevas",     "trait": "universal victor",   "start": 266.666},
    {"index": 21, "name": "Shravana",       "lord": "Moon",    "deity": "Vishnu",          "trait": "cosmic listener",    "start": 280.0},
    {"index": 22, "name": "Dhanishta",      "lord": "Mars",    "deity": "Eight Vasus",     "trait": "wealthy drummer",    "start": 293.333},
    {"index": 23, "name": "Shatabhisha",    "lord": "Rahu",    "deity": "Varuna",          "trait": "lone healer",        "start": 306.666},
    {"index": 24, "name": "Purva Bhadra",   "lord": "Jupiter", "deity": "Aja Ekapada",     "trait": "fierce transformer", "start": 320.0},
    {"index": 25, "name": "Uttara Bhadra",  "lord": "Saturn",  "deity": "Ahir Budhnya",    "trait": "deep serpent",       "start": 333.333},
    {"index": 26, "name": "Revati",         "lord": "Mercury", "deity": "Pushan",          "trait": "gentle shepherd",    "start": 346.666},
]

LAHIRI_AYANAMSA_2000 = 23.853722
AYANAMSA_ANNUAL_RATE = 0.013611

def get_ayanamsa(year: float) -> float:
    return LAHIRI_AYANAMSA_2000 + (year - 2000) * AYANAMSA_ANNUAL_RATE

def get_moon_sidereal_longitude(dob: str, tob: str, city: str, lat: float, lng: float) -> dict:
    try:
        tf = TimezoneFinder()
        tz_name = tf.timezone_at(lat=lat, lng=lng)
        tz = pytz.timezone(tz_name)
        dt_str = f"{dob} {tob}"
        dt_local = datetime.strptime(dt_str, "%Y-%m-%d %H:%M")
        dt_local = tz.localize(dt_local)
        dt_utc = dt_local.astimezone(pytz.utc)
        moon = ephem.Moon()
        observer = ephem.Observer()
        observer.lat = str(lat)
        observer.lon = str(lng)
        observer.date = dt_utc.strftime("%Y/%m/%d %H:%M:%S")
        moon.compute(observer)
        tropical_lon = float(moon.hlong) * (180.0 / 3.14159265)
        year_decimal = dt_utc.year + (dt_utc.timetuple().tm_yday / 365.25)
        ayanamsa = get_ayanamsa(year_decimal)
        sidereal_lon = (tropical_lon - ayanamsa) % 360
        return {
            "tropical_longitude": round(tropical_lon, 4),
            "sidereal_longitude": round(sidereal_lon, 4),
            "ayanamsa": round(ayanamsa, 4),
            "utc_time": dt_utc.strftime("%Y-%m-%d %H:%M:%S UTC"),
            "timezone": tz_name
        }
    except Exception as e:
        return {"error": str(e)}

def get_nakshatra(sidereal_lon: float) -> dict:
    index = int(sidereal_lon / 13.3333)
    index = min(index, 26)
    nakshatra = NAKSHATRAS[index]
    position_in_nakshatra = sidereal_lon - nakshatra["start"]
    pada = int(position_in_nakshatra / 3.3333) + 1
    pada = min(pada, 4)
    boundary_distance = min(
        position_in_nakshatra,
        13.3333 - position_in_nakshatra
    )
    confidence = "high" if boundary_distance > 1.0 else "low"
    return {
        **nakshatra,
        "pada": pada,
        "sidereal_longitude": round(sidereal_lon, 4),
        "boundary_distance": round(boundary_distance, 4),
        "confidence": confidence
    }

def compute_destiny(name: str, dob: str, tob: str, city: str, lat: float, lng: float) -> dict:
    moon_data = get_moon_sidereal_longitude(dob, tob, city, lat, lng)
    if "error" in moon_data:
        return {"error": moon_data["error"]}
    nakshatra = get_nakshatra(moon_data["sidereal_longitude"])
    return {
        "player_name": name,
        "dob": dob,
        "city": city,
        "moon": moon_data,
        "nakshatra": nakshatra,
        "cosmic_origin": f"Born under the {nakshatra['deity']} — the {nakshatra['trait']}",
        "gift": nakshatra["trait"],
        "lord": nakshatra["lord"],
    }
