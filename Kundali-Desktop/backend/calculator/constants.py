# -*- coding: utf-8 -*-
"""
backend/calculator/constants.py

केन्द्रीय स्थिरांक तालिका — सबै Calculator Modules ले यहाँबाट Import गर्नुपर्छ।
सबै sign numbers 1-indexed छन् (1=मेष, ..., 12=मीन)।

Single source of truth for:
  - SIGN_LORDS
  - EXALTATION_SIGNS / DEBILITATION_SIGNS
  - OWN_SIGNS
  - NATURAL_BENEFICS / NATURAL_MALEFICS
  - PLANET_NAMES_NE / EN
  - SIGN_NAMES_NE / EN
"""

# ─────────────────────────────────────────────────────────────────────────────
# Sign Names (1-indexed: 1=Aries ... 12=Pisces)
# ─────────────────────────────────────────────────────────────────────────────

SIGN_NAMES_NE = {
    1: "मेष", 2: "वृष", 3: "मिथुन", 4: "कर्कट", 5: "सिंह", 6: "कन्या",
    7: "तुला", 8: "वृश्चिक", 9: "धनु", 10: "मकर", 11: "कुम्भ", 12: "मीन",
}

SIGN_NAMES_EN = {
    1: "Aries", 2: "Taurus", 3: "Gemini", 4: "Cancer", 5: "Leo", 6: "Virgo",
    7: "Libra", 8: "Scorpio", 9: "Sagittarius", 10: "Capricorn",
    11: "Aquarius", 12: "Pisces",
}

# ─────────────────────────────────────────────────────────────────────────────
# Sign Lords / Rashi Swami (1-indexed)
# Standard BPHS / Parashari rulership
# ─────────────────────────────────────────────────────────────────────────────

SIGN_LORDS = {
    1: "Mars",     # मेष
    2: "Venus",    # वृष
    3: "Mercury",  # मिथुन
    4: "Moon",     # कर्कट
    5: "Sun",      # सिंह
    6: "Mercury",  # कन्या
    7: "Venus",    # तुला
    8: "Mars",     # वृश्चिक
    9: "Jupiter",  # धनु
    10: "Saturn",  # मकर
    11: "Saturn",  # कुम्भ
    12: "Jupiter", # मीन
}

# ─────────────────────────────────────────────────────────────────────────────
# Exaltation Signs (उच्च राशि) — 1-indexed, BPHS standard
# Note: Rahu/Ketu — Parashari BPHS = Taurus/Scorpio (most authoritative);
#       Gemini/Sagittarius is used by some minority traditions.
#       All modules MUST import from here — do not redefine locally.
# ─────────────────────────────────────────────────────────────────────────────

EXALTATION_SIGNS = {
    "Sun":     1,   # मेष (10° deep exaltation)
    "Moon":    2,   # वृष (3° deep exaltation)
    "Mars":    10,  # मकर (28° deep exaltation)
    "Mercury": 6,   # कन्या (15° deep exaltation)
    "Jupiter": 4,   # कर्कट (5° deep exaltation)
    "Venus":   12,  # मीन (27° deep exaltation)
    "Saturn":  7,   # तुला (20° deep exaltation)
    "Rahu":    2,   # वृष (BPHS Ch.3 — single source of truth)
    "Ketu":    8,   # वृश्चिक (BPHS Ch.3 — single source of truth)
}

# Deep exaltation degrees (paramocha) — exact degree of maximum exaltation
EXALTATION_DEGREES = {
    "Sun":     10.0,   # Aries 10°
    "Moon":     3.0,   # Taurus 3°
    "Mars":    28.0,   # Capricorn 28°
    "Mercury": 15.0,   # Virgo 15°
    "Jupiter":  5.0,   # Cancer 5°
    "Venus":   27.0,   # Pisces 27°
    "Saturn":  20.0,   # Libra 20°
    "Rahu":    20.0,   # Taurus 20° (approximate)
    "Ketu":    20.0,   # Scorpio 20° (approximate)
}

# ─────────────────────────────────────────────────────────────────────────────
# Debilitation Signs (नीच राशि) — 1-indexed
# ─────────────────────────────────────────────────────────────────────────────

DEBILITATION_SIGNS = {
    "Sun":     7,   # तुला
    "Moon":    8,   # वृश्चिक
    "Mars":    4,   # कर्कट
    "Mercury": 12,  # मीन
    "Jupiter": 10,  # मकर
    "Venus":   6,   # कन्या
    "Saturn":  1,   # मेष
    "Rahu":    8,   # वृश्चिक (BPHS — opposite of exaltation Taurus)
    "Ketu":    2,   # वृष (BPHS — opposite of exaltation Scorpio)
}

# Deep debilitation degrees
DEBILITATION_DEGREES = {
    "Sun":     10.0,   # Libra 10°
    "Moon":     3.0,   # Scorpio 3°
    "Mars":    28.0,   # Cancer 28°
    "Mercury": 15.0,   # Pisces 15°
    "Jupiter":  5.0,   # Capricorn 5°
    "Venus":   27.0,   # Virgo 27°
    "Saturn":  20.0,   # Aries 20°
    "Rahu":    20.0,   # Scorpio 20°
    "Ketu":    20.0,   # Taurus 20°
}

# ─────────────────────────────────────────────────────────────────────────────
# Own Signs (स्वगृह) — 1-indexed
# ─────────────────────────────────────────────────────────────────────────────

OWN_SIGNS = {
    "Sun":     [5],
    "Moon":    [4],
    "Mars":    [1, 8],
    "Mercury": [3, 6],
    "Jupiter": [9, 12],
    "Venus":   [2, 7],
    "Saturn":  [10, 11],
}

# ─────────────────────────────────────────────────────────────────────────────
# Moolatrikona Signs and Degree Ranges (मूलत्रिकोण) — BPHS Ch.3 v.49-54
# Each planet's Moolatrikona is a sub-range of its own sign with extra strength.
# Format: { planet: (sign_1indexed, start_degree, end_degree) }
# ─────────────────────────────────────────────────────────────────────────────

MOOLATRIKONA = {
    "Sun":     (5,  0.0, 20.0),   # Leo 0°–20°
    "Moon":    (2,  4.0, 30.0),   # Taurus 4°–30°  (Cancer 0°–3° is own only)
    "Mars":    (1,  0.0, 12.0),   # Aries 0°–12°   (Scorpio is own only)
    "Mercury": (6, 16.0, 20.0),   # Virgo 16°–20°  (rest of Virgo is own)
    "Jupiter": (9,  0.0, 10.0),   # Sagittarius 0°–10°  (Pisces is own only)
    "Venus":   (7,  0.0, 15.0),   # Libra 0°–15°   (Taurus is own only)
    "Saturn":  (11, 0.0, 20.0),   # Aquarius 0°–20° (Capricorn is own only)
}

# ─────────────────────────────────────────────────────────────────────────────
# Natural Benefics & Malefics
# ─────────────────────────────────────────────────────────────────────────────

NATURAL_BENEFICS = ["Moon", "Mercury", "Jupiter", "Venus"]
NATURAL_MALEFICS = ["Sun", "Mars", "Saturn", "Rahu", "Ketu"]

# ─────────────────────────────────────────────────────────────────────────────
# Planet Names — Nepali & English
# ─────────────────────────────────────────────────────────────────────────────

PLANET_NAMES_NE = {
    "Sun":     "सूर्य",
    "Moon":    "चन्द्र",
    "Mars":    "मङ्गल",
    "Mercury": "बुध",
    "Jupiter": "बृहस्पति",
    "Venus":   "शुक्र",
    "Saturn":  "शनि",
    "Rahu":    "राहु",
    "Ketu":    "केतु",
    "Lagna":   "लग्न",
}

PLANET_NAMES_EN = {
    "Sun": "Sun", "Moon": "Moon", "Mars": "Mars", "Mercury": "Mercury",
    "Jupiter": "Jupiter", "Venus": "Venus", "Saturn": "Saturn",
    "Rahu": "Rahu", "Ketu": "Ketu",
}

# ─────────────────────────────────────────────────────────────────────────────
# House Classifications
# ─────────────────────────────────────────────────────────────────────────────

KENDRA_HOUSES   = [1, 4, 7, 10]   # केन्द्र भाव
TRIKONA_HOUSES  = [1, 5, 9]       # त्रिकोण भाव
DUSTHANA_HOUSES = [6, 8, 12]      # दुस्थान भाव
UPACHAYA_HOUSES = [3, 6, 10, 11]  # उपचय भाव

# ─────────────────────────────────────────────────────────────────────────────
# Parashari Special Aspects (special drishti beyond 7th)
# ─────────────────────────────────────────────────────────────────────────────

SPECIAL_ASPECTS = {
    "Mars":    [4, 7, 8],
    "Jupiter": [5, 7, 9],
    "Saturn":  [3, 7, 10],
    "Rahu":    [5, 7, 9],
    "Ketu":    [5, 7, 9],
}

# ─────────────────────────────────────────────────────────────────────────────
# Helper functions
# ─────────────────────────────────────────────────────────────────────────────

def sign_lord(sign_1indexed: int) -> str:
    """Return the lord of a sign given 1-indexed sign number (1-12)."""
    return SIGN_LORDS.get(sign_1indexed, "Mars")


def sign_lord_from_0idx(sign_0indexed: int) -> str:
    """Return the lord of a sign given 0-indexed sign number (0-11)."""
    return SIGN_LORDS.get(sign_0indexed + 1, "Mars")


def is_exalted(planet_name: str, sign_1indexed: int) -> bool:
    """True if the planet is exalted in the given 1-indexed sign."""
    return EXALTATION_SIGNS.get(planet_name) == sign_1indexed


def is_debilitated(planet_name: str, sign_1indexed: int) -> bool:
    """True if the planet is debilitated in the given 1-indexed sign."""
    return DEBILITATION_SIGNS.get(planet_name) == sign_1indexed


def is_own_sign(planet_name: str, sign_1indexed: int) -> bool:
    """True if the planet is in its own sign (1-indexed)."""
    return sign_1indexed in OWN_SIGNS.get(planet_name, [])


def is_moolatrikona(planet_name: str, sign_1indexed: int, degree_in_sign: float) -> bool:
    """True if the planet is in its Moolatrikona range (BPHS Ch.3).
    
    Args:
        planet_name: e.g. "Sun", "Moon"
        sign_1indexed: 1=Aries ... 12=Pisces
        degree_in_sign: 0.0 to 29.999° within the sign
    """
    mt = MOOLATRIKONA.get(planet_name)
    if mt is None:
        return False
    mt_sign, mt_start, mt_end = mt
    return sign_1indexed == mt_sign and mt_start <= degree_in_sign < mt_end


def get_dignity(planet_name: str, sign_1indexed: int, degree_in_sign: float = 0.0) -> str:
    """Return the highest dignity tier for a planet in a given sign+degree.
    
    Returns one of: 'exalted', 'moolatrikona', 'own', 'neutral', 'debilitated'
    Uses BPHS priority: exalted > moolatrikona > own > neutral/enemy > debilitated.
    """
    if EXALTATION_SIGNS.get(planet_name) == sign_1indexed:
        return "exalted"
    if is_moolatrikona(planet_name, sign_1indexed, degree_in_sign):
        return "moolatrikona"
    if is_own_sign(planet_name, sign_1indexed):
        return "own"
    if DEBILITATION_SIGNS.get(planet_name) == sign_1indexed:
        return "debilitated"
    return "neutral"
