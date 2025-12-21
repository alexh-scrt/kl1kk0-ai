"""
=============================================================================
ASTROLOGY MODULE - Natal Chart and Celestial Calculations
=============================================================================

This module provides astrological calculations for the Homunculus system,
including natal chart generation, moon phase tracking, and celestial cycle
effects on personality and mood.

DESIGN PHILOSOPHY:
------------------
The astrology system provides a layer of cosmic determinism that adds depth
and predictability to the Homunculus personality. While not scientifically
accurate (we use simplified calculations), it creates a consistent framework
for personality modulation based on birth time and current celestial positions.

KEY CONCEPTS:
-------------
1. Natal Chart: Fixed planetary positions at birth time that influence
   base personality traits (immutable, calculated once at birth)

2. Transiting Cycles: Current celestial events that modulate mood and
   behavior (dynamic, recalculated periodically)

3. Moon Phases: 29.5-day lunar cycle affecting emotional baseline

4. Mercury Retrograde: ~3 times/year event affecting communication

SIMPLIFICATIONS:
----------------
- Uses simplified elliptical orbit calculations rather than ephemeris tables
- Approximates planetary positions (within ~5 degrees accuracy)
- Does not account for precession of equinoxes
- Uses tropical zodiac (Western astrology) convention

These simplifications are intentional - the goal is creating a coherent
personality system, not astronomical precision.

=============================================================================
"""

from datetime import datetime, timezone
from enum import Enum
from typing import Optional, Tuple
import math

from .models.base import ZodiacSign


# =============================================================================
# ASTRONOMICAL CONSTANTS
# =============================================================================
# These constants define the orbital parameters used in calculations.
# Values are approximate but sufficient for personality modulation purposes.

# Julian Date of J2000.0 epoch (January 1, 2000, 12:00 TT)
# Used as reference point for all orbital calculations
J2000_EPOCH = 2451545.0

# Synodic month length in days (new moon to new moon)
# Used for moon phase calculations
SYNODIC_MONTH = 29.530588853

# Known new moon reference point (January 6, 2000, 18:14 UTC)
# Used to calculate current moon phase
NEW_MOON_REFERENCE = 2451550.1

# Orbital periods in Earth days (approximate)
# Used to calculate current positions of planets
ORBITAL_PERIODS = {
    "sun": 365.25,           # Earth's orbit = Sun's apparent motion
    "moon": 27.321661,       # Sidereal month (vs background stars)
    "mercury": 87.969,       # Fastest planet
    "venus": 224.701,        # ~7.5 months
    "mars": 686.971,         # ~1.88 years
    "jupiter": 4332.59,      # ~11.86 years
    "saturn": 10759.22,      # ~29.46 years
}

# Ecliptic longitude at J2000.0 epoch (degrees)
# Starting positions for orbital calculations
EPOCH_LONGITUDES = {
    "sun": 280.46,
    "moon": 218.32,
    "mercury": 252.25,
    "venus": 181.98,
    "mars": 355.45,
    "jupiter": 34.40,
    "saturn": 49.94,
}


# =============================================================================
# MOON PHASE ENUMERATION
# =============================================================================

class MoonPhase(str, Enum):
    """
    The eight traditional phases of the lunar cycle.

    Each phase represents approximately 3.7 days of the 29.5-day cycle
    and carries distinct symbolic/energetic associations in astrological
    tradition.

    PERSONALITY EFFECTS (when enabled in config):
    ---------------------------------------------
    - NEW_MOON: Introspective, lower energy, good for rest
    - WAXING_CRESCENT: Building energy, initiating projects
    - FIRST_QUARTER: Active problem-solving, tension/challenge
    - WAXING_GIBBOUS: Refining, adjusting, building momentum
    - FULL_MOON: Peak energy, emotional intensity, culmination
    - WANING_GIBBOUS: Sharing, teaching, gratitude
    - LAST_QUARTER: Releasing, letting go, evaluation
    - WANING_CRESCENT: Rest, reflection, preparation for new cycle
    """
    NEW_MOON = "new_moon"
    WAXING_CRESCENT = "waxing_crescent"
    FIRST_QUARTER = "first_quarter"
    WAXING_GIBBOUS = "waxing_gibbous"
    FULL_MOON = "full_moon"
    WANING_GIBBOUS = "waning_gibbous"
    LAST_QUARTER = "last_quarter"
    WANING_CRESCENT = "waning_crescent"


# =============================================================================
# CORE CALCULATION FUNCTIONS
# =============================================================================

def datetime_to_julian(dt: datetime) -> float:
    """
    Convert a datetime to Julian Date.

    Julian Date is a continuous count of days since the beginning of the
    Julian Period (January 1, 4713 BC). It's the standard time system
    used in astronomy for calculating celestial positions.

    Algorithm:
    ----------
    Uses the standard astronomical algorithm for Gregorian calendar dates.
    Accounts for the irregular month lengths and leap years.

    Args:
        dt: Python datetime object (should be UTC for accuracy)

    Returns:
        Julian Date as float (integer part = day, fractional = time)

    Example:
        >>> datetime_to_julian(datetime(2000, 1, 1, 12, 0, 0))
        2451545.0  # J2000.0 epoch
    """
    # Ensure we're working with UTC
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=timezone.utc)

    # Extract date components
    year = dt.year
    month = dt.month
    day = dt.day

    # Add fractional day for time
    day_fraction = (dt.hour + dt.minute / 60 + dt.second / 3600) / 24

    # Adjust for January/February (treated as months 13/14 of previous year)
    if month <= 2:
        year -= 1
        month += 12

    # Gregorian calendar correction
    a = int(year / 100)
    b = 2 - a + int(a / 4)

    # Calculate Julian Date
    jd = (
        int(365.25 * (year + 4716)) +
        int(30.6001 * (month + 1)) +
        day + day_fraction + b - 1524.5
    )

    return jd


def calculate_ecliptic_longitude(
    planet: str,
    julian_date: float
) -> float:
    """
    Calculate the ecliptic longitude of a planet at a given time.

    Ecliptic longitude is the angular distance along the ecliptic
    (the Sun's apparent path through the sky) measured in degrees
    from the vernal equinox (0° Aries).

    This uses a simplified circular orbit model. Real planetary orbits
    are elliptical with various perturbations, but this approximation
    is sufficient for astrological personality purposes.

    Args:
        planet: Name of celestial body ("sun", "moon", "mercury", etc.)
        julian_date: Time of calculation as Julian Date

    Returns:
        Ecliptic longitude in degrees (0-360)

    Raises:
        ValueError: If planet name is not recognized
    """
    if planet not in ORBITAL_PERIODS:
        raise ValueError(f"Unknown planet: {planet}")

    # Calculate days since J2000.0 epoch
    days_since_epoch = julian_date - J2000_EPOCH

    # Calculate degrees traveled since epoch
    # degrees = (days / orbital_period) * 360
    degrees_traveled = (days_since_epoch / ORBITAL_PERIODS[planet]) * 360

    # Add to starting position and normalize to 0-360
    longitude = (EPOCH_LONGITUDES[planet] + degrees_traveled) % 360

    return longitude


def longitude_to_zodiac(longitude: float) -> Tuple[ZodiacSign, float]:
    """
    Convert ecliptic longitude to zodiac sign and degree within sign.

    The zodiac is divided into 12 equal 30° segments starting at
    0° Aries (the vernal equinox point). This function determines
    which segment a given longitude falls into.

    Args:
        longitude: Ecliptic longitude in degrees (0-360)

    Returns:
        Tuple of (ZodiacSign, degrees_within_sign)
        - ZodiacSign: The zodiac sign (Aries through Pisces)
        - degrees_within_sign: Position within that sign (0-30)

    Example:
        >>> longitude_to_zodiac(45.5)
        (ZodiacSign.TAURUS, 15.5)  # 15°30' Taurus
    """
    # Normalize longitude to 0-360
    longitude = longitude % 360

    # Each sign spans 30 degrees
    sign_index = int(longitude / 30)
    degrees_in_sign = longitude % 30

    # Map index to zodiac sign
    signs = list(ZodiacSign)
    return signs[sign_index], degrees_in_sign


def calculate_planet_sign(
    planet: str,
    dt: datetime
) -> ZodiacSign:
    """
    Calculate which zodiac sign a planet occupies at a given time.

    This is the primary function for natal chart calculation. For each
    planet, we determine its position and convert to zodiac sign.

    Args:
        planet: Name of celestial body
        dt: Datetime for calculation (UTC recommended)

    Returns:
        ZodiacSign that the planet occupies

    Example:
        >>> calculate_planet_sign("sun", datetime(1990, 7, 15, 12, 0))
        ZodiacSign.CANCER  # Mid-July = Cancer season
    """
    julian_date = datetime_to_julian(dt)
    longitude = calculate_ecliptic_longitude(planet, julian_date)
    sign, _ = longitude_to_zodiac(longitude)
    return sign


# =============================================================================
# NATAL CHART GENERATION
# =============================================================================

def generate_natal_chart(birth_datetime: datetime) -> dict[str, ZodiacSign]:
    """
    Generate a complete natal chart for a given birth time.

    The natal chart captures the positions of all major celestial bodies
    at the moment of birth. In the Homunculus system, this creates a
    fixed "cosmic fingerprint" that influences base personality traits.

    ASTROLOGICAL SIGNIFICANCE:
    --------------------------
    - Sun Sign: Core identity, ego, life purpose
    - Moon Sign: Emotional nature, instincts, inner self
    - Mercury: Communication style, thought patterns
    - Venus: Values, aesthetics, relationship style
    - Mars: Drive, aggression, how one takes action
    - Jupiter: Growth, optimism, expansion
    - Saturn: Discipline, limits, lessons

    Args:
        birth_datetime: Exact birth time (UTC recommended for accuracy)

    Returns:
        Dictionary mapping planet names to their zodiac signs

    Example:
        >>> chart = generate_natal_chart(datetime(2025, 1, 15, 14, 32))
        >>> chart["sun"]
        ZodiacSign.CAPRICORN
    """
    planets = ["sun", "moon", "mercury", "venus", "mars", "jupiter", "saturn"]

    chart = {}
    for planet in planets:
        chart[planet] = calculate_planet_sign(planet, birth_datetime)

    return chart


# =============================================================================
# MOON PHASE CALCULATIONS
# =============================================================================

def calculate_moon_phase(dt: Optional[datetime] = None) -> MoonPhase:
    """
    Calculate the current moon phase.

    Uses the synodic month (new moon to new moon cycle) to determine
    which of the 8 traditional phases the moon is currently in.

    Args:
        dt: Datetime to calculate for (default: now)

    Returns:
        Current MoonPhase

    Moon Phase Ranges:
    ------------------
    - NEW_MOON:        0.000 - 0.125 (0° - 45°)
    - WAXING_CRESCENT: 0.125 - 0.250 (45° - 90°)
    - FIRST_QUARTER:   0.250 - 0.375 (90° - 135°)
    - WAXING_GIBBOUS:  0.375 - 0.500 (135° - 180°)
    - FULL_MOON:       0.500 - 0.625 (180° - 225°)
    - WANING_GIBBOUS:  0.625 - 0.750 (225° - 270°)
    - LAST_QUARTER:    0.750 - 0.875 (270° - 315°)
    - WANING_CRESCENT: 0.875 - 1.000 (315° - 360°)
    """
    if dt is None:
        dt = datetime.now(timezone.utc)

    julian_date = datetime_to_julian(dt)

    # Calculate days since known new moon
    days_since_new = julian_date - NEW_MOON_REFERENCE

    # Calculate phase as fraction of synodic month (0.0 = new, 0.5 = full)
    phase_fraction = (days_since_new % SYNODIC_MONTH) / SYNODIC_MONTH

    # Map fraction to phase enum
    if phase_fraction < 0.125:
        return MoonPhase.NEW_MOON
    elif phase_fraction < 0.250:
        return MoonPhase.WAXING_CRESCENT
    elif phase_fraction < 0.375:
        return MoonPhase.FIRST_QUARTER
    elif phase_fraction < 0.500:
        return MoonPhase.WAXING_GIBBOUS
    elif phase_fraction < 0.625:
        return MoonPhase.FULL_MOON
    elif phase_fraction < 0.750:
        return MoonPhase.WANING_GIBBOUS
    elif phase_fraction < 0.875:
        return MoonPhase.LAST_QUARTER
    else:
        return MoonPhase.WANING_CRESCENT


def get_moon_phase_effect(phase: MoonPhase) -> dict[str, float]:
    """
    Get the humor effects for a given moon phase.

    Each moon phase has subtle effects on the emotional baseline,
    creating natural rhythms in the Homunculus's mood patterns.

    The effects are designed to be noticeable but not overwhelming,
    adding texture to the personality without dominating it.

    Args:
        phase: Current moon phase

    Returns:
        Dictionary of humor adjustments (added to baseline)

    Effect Philosophy:
    ------------------
    - New Moon: Introspective, slightly melancholic
    - Waxing phases: Increasing energy and optimism
    - Full Moon: Peak emotional intensity
    - Waning phases: Decreasing energy, more reflective
    """
    effects = {
        MoonPhase.NEW_MOON: {
            "sanguine": -0.05,
            "choleric": -0.03,
            "melancholic": 0.05,
            "phlegmatic": 0.03,
        },
        MoonPhase.WAXING_CRESCENT: {
            "sanguine": 0.02,
            "choleric": 0.03,
            "melancholic": 0.00,
            "phlegmatic": 0.00,
        },
        MoonPhase.FIRST_QUARTER: {
            "sanguine": 0.03,
            "choleric": 0.05,
            "melancholic": 0.02,
            "phlegmatic": -0.02,
        },
        MoonPhase.WAXING_GIBBOUS: {
            "sanguine": 0.05,
            "choleric": 0.03,
            "melancholic": 0.00,
            "phlegmatic": 0.02,
        },
        MoonPhase.FULL_MOON: {
            "sanguine": 0.05,
            "choleric": 0.05,
            "melancholic": 0.05,
            "phlegmatic": 0.05,
        },
        MoonPhase.WANING_GIBBOUS: {
            "sanguine": 0.03,
            "choleric": 0.00,
            "melancholic": 0.02,
            "phlegmatic": 0.05,
        },
        MoonPhase.LAST_QUARTER: {
            "sanguine": 0.00,
            "choleric": -0.02,
            "melancholic": 0.03,
            "phlegmatic": 0.03,
        },
        MoonPhase.WANING_CRESCENT: {
            "sanguine": -0.03,
            "choleric": -0.05,
            "melancholic": 0.03,
            "phlegmatic": 0.05,
        },
    }

    return effects.get(phase, {"sanguine": 0, "choleric": 0, "melancholic": 0, "phlegmatic": 0})


# =============================================================================
# MERCURY RETROGRADE DETECTION
# =============================================================================

def is_mercury_retrograde(dt: Optional[datetime] = None) -> bool:
    """
    Determine if Mercury is in apparent retrograde motion.

    Mercury retrograde occurs when Mercury appears to move backward
    relative to Earth due to the planets' orbital mechanics. This
    happens approximately 3 times per year for about 3 weeks each time.

    In astrological tradition, Mercury retrograde is associated with
    communication difficulties, technology glitches, and the need
    for review and reflection.

    IMPLEMENTATION NOTE:
    --------------------
    This uses a simplified calculation based on Mercury's synodic period.
    Real retrograde calculations require considering the relative positions
    of Earth and Mercury. This approximation captures the general pattern.

    Args:
        dt: Datetime to check (default: now)

    Returns:
        True if Mercury is retrograde, False otherwise
    """
    if dt is None:
        dt = datetime.now(timezone.utc)

    julian_date = datetime_to_julian(dt)

    # Mercury's synodic period (relative to Earth) ~116 days
    # Retrograde occurs for ~22 days of this cycle
    MERCURY_SYNODIC_PERIOD = 115.88
    RETROGRADE_DURATION = 22

    # Reference point: Mercury stationed retrograde on Jan 14, 2022
    RETROGRADE_REFERENCE = 2459594.0

    # Calculate position in synodic cycle
    days_since_reference = julian_date - RETROGRADE_REFERENCE
    cycle_position = days_since_reference % MERCURY_SYNODIC_PERIOD

    # Mercury is retrograde for first ~22 days of cycle
    return cycle_position < RETROGRADE_DURATION


# =============================================================================
# COMPOSITE ASTROLOGICAL STATE
# =============================================================================

def get_current_astrological_state(
    birth_datetime: datetime,
    current_datetime: Optional[datetime] = None
) -> dict:
    """
    Get the complete current astrological state for the Homunculus.

    This function combines all astrological factors into a single state
    object that can be used by the mood and expression systems.

    Args:
        birth_datetime: Birth time for natal chart
        current_datetime: Current time for transits (default: now)

    Returns:
        Dictionary containing:
        - natal_chart: Fixed birth chart
        - current_sun_sign: Current zodiac season
        - moon_phase: Current lunar phase
        - moon_phase_effects: Humor adjustments from moon
        - mercury_retrograde: Whether Mercury is retrograde
        - sun_return_proximity: Days until/since birthday (for mood boost)
    """
    if current_datetime is None:
        current_datetime = datetime.now(timezone.utc)

    # Generate natal chart (fixed at birth)
    natal_chart = generate_natal_chart(birth_datetime)

    # Current positions
    current_sun = calculate_planet_sign("sun", current_datetime)
    moon_phase = calculate_moon_phase(current_datetime)
    mercury_retro = is_mercury_retrograde(current_datetime)

    # Calculate sun return proximity (days until next birthday)
    current_year = current_datetime.year
    birthday_this_year = birth_datetime.replace(year=current_year)
    if birthday_this_year.tzinfo is None:
        birthday_this_year = birthday_this_year.replace(tzinfo=timezone.utc)

    days_to_birthday = (birthday_this_year - current_datetime).days
    if days_to_birthday < 0:
        birthday_next_year = birth_datetime.replace(year=current_year + 1)
        if birthday_next_year.tzinfo is None:
            birthday_next_year = birthday_next_year.replace(tzinfo=timezone.utc)
        days_to_birthday = (birthday_next_year - current_datetime).days

    return {
        "natal_chart": natal_chart,
        "current_sun_sign": current_sun,
        "moon_phase": moon_phase,
        "moon_phase_effects": get_moon_phase_effect(moon_phase),
        "mercury_retrograde": mercury_retro,
        "sun_return_proximity": days_to_birthday,
    }


# =============================================================================
# ZODIAC SIGN CHARACTERISTICS
# =============================================================================

# Personality modifiers by Sun sign
# These provide subtle adjustments to base temperament
ZODIAC_MODIFIERS: dict[ZodiacSign, dict[str, float]] = {
    ZodiacSign.ARIES: {
        "choleric": 0.10,
        "action_threshold": -0.05,
        "directness": 0.10,
    },
    ZodiacSign.TAURUS: {
        "phlegmatic": 0.10,
        "conscientiousness": 0.05,
        "novelty_threshold": 0.05,
    },
    ZodiacSign.GEMINI: {
        "sanguine": 0.08,
        "verbosity": 0.10,
        "novelty_threshold": -0.05,
    },
    ZodiacSign.CANCER: {
        "phlegmatic": 0.10,
        "empathy": 0.10,
        "melancholic": 0.05,
    },
    ZodiacSign.LEO: {
        "choleric": 0.08,
        "sanguine": 0.08,
        "expression_threshold": -0.05,
    },
    ZodiacSign.VIRGO: {
        "melancholic": 0.08,
        "conscientiousness": 0.10,
        "directness": 0.05,
    },
    ZodiacSign.LIBRA: {
        "phlegmatic": 0.08,
        "agreeableness": 0.05,
        "conflict_sensitivity": 0.05,
    },
    ZodiacSign.SCORPIO: {
        "choleric": 0.05,
        "melancholic": 0.08,
        "empathy": 0.05,
    },
    ZodiacSign.SAGITTARIUS: {
        "sanguine": 0.10,
        "openness": 0.05,
        "novelty_threshold": -0.05,
    },
    ZodiacSign.CAPRICORN: {
        "melancholic": 0.08,
        "conscientiousness": 0.10,
        "resolution_threshold": -0.05,
    },
    ZodiacSign.AQUARIUS: {
        "sanguine": 0.05,
        "openness": 0.10,
        "abstraction": 0.05,
    },
    ZodiacSign.PISCES: {
        "phlegmatic": 0.10,
        "empathy": 0.10,
        "abstraction": 0.05,
    },
}


def get_zodiac_modifiers(sun_sign: ZodiacSign) -> dict[str, float]:
    """
    Get personality modifiers for a given Sun sign.

    These modifiers are applied on top of archetype-based personality
    to create additional individual variation based on birth time.

    Args:
        sun_sign: The Sun sign from natal chart

    Returns:
        Dictionary of personality trait modifiers
    """
    return ZODIAC_MODIFIERS.get(sun_sign, {})
