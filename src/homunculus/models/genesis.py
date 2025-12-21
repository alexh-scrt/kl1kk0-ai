"""
KL1KK0 Homunculus Genesis Layer Models
======================================

This module defines the immutable identity data that is set once at the
"birth" of the Homunculus and cannot be changed thereafter.

Philosophical Background:
-------------------------
The Genesis layer represents the "nature" in the nature vs nurture equation.
Just as a person cannot change their birthdate or genetic makeup, the Homunculus
has certain fixed characteristics that form the foundation of its identity.

This creates:
1. A sense of authentic, stable identity
2. Deterministic variation (different birth dates = different charts)
3. A "birth certificate" that makes each Homunculus unique
4. Grounding for astrological cycle calculations

Components:
-----------
1. **Identity**: Name, gender, birth datetime/location
2. **Archetype**: The primary personality template
3. **Natal Chart**: Calculated astrological chart from birth data

Immutability:
-------------
All Genesis models use `frozen=True` in their Pydantic config.
This means any attempt to modify them after creation will raise an error.

Example:
    genesis = Genesis(
        name="KL1KK0",
        birth_datetime=datetime(2025, 1, 15, 14, 32),
        gender=Gender.NON_BINARY,
        archetype=Archetype.SAGE
    )
    genesis.name = "NewName"  # Raises ValidationError!
"""

from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field, ConfigDict

from homunculus.models.base import Gender, Archetype, ZodiacSign


class NatalChart(BaseModel):
    """
    Astrological natal chart calculated from birth datetime.

    Purpose:
    --------
    The natal chart captures the "cosmic configuration" at the moment of the
    Homunculus's birth. It provides:

    1. **Baseline Modulations**: Sun sign affects overall temperament bias
    2. **Emotional Patterns**: Moon sign influences emotional baselines
    3. **External Presentation**: Rising sign affects communication style
    4. **Communication Style**: Mercury sign affects verbal expression
    5. **Relationship Style**: Venus sign affects connection behaviors
    6. **Drive Expression**: Mars sign affects action/energy patterns

    How It's Used:
    --------------
    The astrological engine reads the natal chart to:
    - Calculate long-term personality modifiers
    - Determine sensitivity to current planetary transits
    - Generate deterministic-but-complex cyclical patterns

    Element Associations:
    ---------------------
    Fire Signs (Aries, Leo, Sagittarius):
        → Choleric humor affinity
        → Higher baseline energy and assertiveness

    Earth Signs (Taurus, Virgo, Capricorn):
        → Melancholic humor affinity
        → Higher baseline conscientiousness and caution

    Air Signs (Gemini, Libra, Aquarius):
        → Sanguine humor affinity
        → Higher baseline curiosity and sociability

    Water Signs (Cancer, Scorpio, Pisces):
        → Phlegmatic humor affinity
        → Higher baseline empathy and emotional depth

    Calculation:
    ------------
    For the POC, we use simplified calculations:
    - Sun sign: Standard zodiac date ranges
    - Moon sign: Approximated from lunar cycle position at birth
    - Rising sign: Based on birth hour (2-hour segments)
    - Others: Simplified offsets from sun sign

    A future version could integrate with a proper ephemeris library
    for astronomically accurate calculations.

    Attributes:
    -----------
    sun_sign : ZodiacSign
        Primary identity. Calculated from birth month/day.
        Affects overall personality tendency.

    moon_sign : ZodiacSign
        Emotional core. Calculated from lunar cycle at birth.
        Affects baseline emotional patterns and phlegmatic baseline.

    rising_sign : ZodiacSign
        Social mask. Calculated from birth hour.
        Affects how the Homunculus presents to others.

    mercury_sign : ZodiacSign
        Communication planet. Usually near sun sign.
        Affects verbal expression style and thinking patterns.

    venus_sign : ZodiacSign
        Love/connection planet. Usually within 2 signs of sun.
        Affects relationship behaviors and phlegmatic responses.

    mars_sign : ZodiacSign
        Action/drive planet. Varies widely.
        Affects choleric baseline and drive expression.

    calculated_at : datetime
        When this chart was calculated (for versioning).
    """

    model_config = ConfigDict(frozen=True)

    sun_sign: ZodiacSign = Field(
        description="Primary zodiac sign based on birth date. "
        "Represents core identity and conscious self."
    )

    moon_sign: ZodiacSign = Field(
        description="Lunar sign at birth. "
        "Represents emotional nature, instincts, and inner life."
    )

    rising_sign: ZodiacSign = Field(
        description="Ascendant sign based on birth time. "
        "Represents outward personality and first impressions."
    )

    mercury_sign: ZodiacSign = Field(
        description="Mercury's position at birth. "
        "Represents communication style and thought patterns."
    )

    venus_sign: ZodiacSign = Field(
        description="Venus's position at birth. "
        "Represents love style, aesthetic preferences, and values."
    )

    mars_sign: ZodiacSign = Field(
        description="Mars's position at birth. "
        "Represents drive, ambition, and action style."
    )

    calculated_at: datetime = Field(
        default_factory=datetime.utcnow,
        description="Timestamp when this chart was calculated."
    )

    def get_element_balance(self) -> dict[str, int]:
        """
        Calculate the balance of elements in this chart.

        Returns:
        --------
        dict[str, int]
            Count of signs in each element: fire, earth, air, water

        Example:
            >>> chart.get_element_balance()
            {'fire': 2, 'earth': 1, 'air': 2, 'water': 1}
        """
        element_map = {
            ZodiacSign.ARIES: "fire", ZodiacSign.LEO: "fire", ZodiacSign.SAGITTARIUS: "fire",
            ZodiacSign.TAURUS: "earth", ZodiacSign.VIRGO: "earth", ZodiacSign.CAPRICORN: "earth",
            ZodiacSign.GEMINI: "air", ZodiacSign.LIBRA: "air", ZodiacSign.AQUARIUS: "air",
            ZodiacSign.CANCER: "water", ZodiacSign.SCORPIO: "water", ZodiacSign.PISCES: "water",
        }

        balance = {"fire": 0, "earth": 0, "air": 0, "water": 0}
        for sign in [self.sun_sign, self.moon_sign, self.rising_sign,
                     self.mercury_sign, self.venus_sign, self.mars_sign]:
            element = element_map[sign]
            balance[element] += 1

        return balance

    def get_dominant_element(self) -> str:
        """
        Get the most represented element in this chart.

        Returns:
        --------
        str
            The dominant element: 'fire', 'earth', 'air', or 'water'
        """
        balance = self.get_element_balance()
        return max(balance, key=balance.get)


class Genesis(BaseModel):
    """
    The immutable birth identity of the Homunculus.

    Purpose:
    --------
    Genesis is the "birth certificate" of the Homunculus. It contains all
    information that is fixed at creation and cannot be changed. This provides:

    1. **Stable Identity**: The Homunculus always knows who it is
    2. **Deterministic Personalization**: Same birth data = same natal chart
    3. **Grounding for Cycles**: Astrological calculations need birth data
    4. **User Customization Point**: Users choose these at creation time

    Lifecycle:
    ----------
    1. DORMANT: Genesis not yet set (system not alive)
    2. NASCENT: Genesis set, but natal chart not calculated
    3. ALIVE: Full Genesis with calculated natal chart

    Creation Flow:
    --------------
    1. User provides: name, birth_datetime, gender, archetype
    2. System calculates: natal_chart from birth_datetime + location
    3. Genesis is frozen and stored

    After this, the Homunculus has its permanent identity.

    Attributes:
    -----------
    name : str
        The chosen name of the Homunculus.
        Used in self-reference and user interactions.

    birth_datetime : datetime
        The exact moment of "birth" (creation).
        Used for natal chart calculation and age tracking.

    birth_location : tuple[float, float] | None
        Optional (latitude, longitude) of birth.
        If provided, enables more accurate rising sign calculation.
        If None, a default is used.

    gender : Gender
        The gender identity of the Homunculus.
        Affects subtle personality modifiers and voice selection.

    archetype : Archetype
        The primary personality archetype.
        Provides defaults for temperament and drive weights.

    natal_chart : NatalChart | None
        The calculated astrological chart.
        None initially, calculated after birth data is set.

    Example:
    --------
        genesis = Genesis(
            name="KL1KK0",
            birth_datetime=datetime(2025, 1, 15, 14, 32, 0),
            birth_location=(51.5074, -0.1278),  # London
            gender=Gender.NON_BINARY,
            archetype=Archetype.SAGE
        )

        # Later, natal chart is calculated and added
        genesis = genesis.model_copy(update={
            "natal_chart": calculate_natal_chart(genesis.birth_datetime, genesis.birth_location)
        })
    """

    model_config = ConfigDict(frozen=True)

    name: str = Field(
        min_length=1,
        max_length=50,
        description="The name of the Homunculus. "
        "This is how it refers to itself and how users address it."
    )

    birth_datetime: datetime = Field(
        description="The exact datetime of the Homunculus's 'birth' (creation). "
        "Used for natal chart calculation and tracking developmental age."
    )

    birth_location: Optional[tuple[float, float]] = Field(
        default=None,
        description="Optional (latitude, longitude) of birth location. "
        "Used for more accurate astrological calculations. "
        "If None, defaults to (0.0, 0.0) for calculations."
    )

    gender: Gender = Field(
        description="The gender identity of the Homunculus. "
        "Affects subtle personality modifiers and voice characteristics."
    )

    archetype: Archetype = Field(
        description="The primary personality archetype. "
        "Provides initial defaults for temperament and behavioral tendencies."
    )

    natal_chart: Optional[NatalChart] = Field(
        default=None,
        description="The calculated natal chart based on birth data. "
        "None until explicitly calculated after Genesis is created."
    )

    def get_age_hours(self) -> float:
        """
        Calculate the age of the Homunculus in hours since birth.

        Returns:
        --------
        float
            Hours elapsed since birth_datetime

        Note:
        -----
        This is wall-clock time, not interaction time.
        For developmental stage, use interaction_hours from ConsciousnessState.
        """
        now = datetime.utcnow()
        delta = now - self.birth_datetime
        return delta.total_seconds() / 3600.0

    def is_complete(self) -> bool:
        """
        Check if Genesis is complete (natal chart calculated).

        Returns:
        --------
        bool
            True if natal_chart is present, False otherwise
        """
        return self.natal_chart is not None

    def with_natal_chart(self, chart: NatalChart) -> "Genesis":
        """
        Create a new Genesis with the natal chart set.

        Since Genesis is frozen, this returns a new instance.

        Parameters:
        -----------
        chart : NatalChart
            The calculated natal chart to attach

        Returns:
        --------
        Genesis
            New Genesis instance with natal chart included
        """
        return self.model_copy(update={"natal_chart": chart})
