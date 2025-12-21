"""
KL1KK0 Homunculus Humors Layer Models
=====================================

This module defines the dynamic mood state of the Homunculus - the four
classical humors that are constantly in flux based on stimuli, time, and
internal dynamics.

Historical Background:
----------------------
The four humors (blood, yellow bile, black bile, phlegm) were a medical
theory from ancient Greece through the Renaissance. While scientifically
obsolete for medicine, the system provides an elegant framework for
modeling emotional dynamics:

1. **Four distinct dimensions** that can combine in complex ways
2. **Natural metaphors** (fire, water, air, earth) people intuit
3. **Opposing pairs** that inhibit each other realistically
4. **Rich vocabulary** for describing emotional states

We use the temperamental interpretations (sanguine, choleric, melancholic,
phlegmatic) rather than the bodily fluids, of course.

System Dynamics:
----------------
Humors are NOT static personality traits - they are constantly changing:

1. **Stimuli** push humors up or down instantly
2. **Decay** pulls humors back toward baseline over time
3. **Inhibition** causes high humors to suppress their opposites
4. **Baselines** are modulated by astrological/circadian cycles
5. **Bounds** prevent humors from going to 0 or 1 completely

This creates organic, unpredictable-but-explainable mood dynamics.

The Four Humors:
----------------
SANGUINE (Air) - Blood:
    The humor of optimism, enthusiasm, and social engagement.
    Associated with spring, morning, youth.
    High: cheerful, energetic, curious, talkative
    Low: flat, seeking stimulation, bored

CHOLERIC (Fire) - Yellow Bile:
    The humor of drive, passion, and assertiveness.
    Associated with summer, noon, early adulthood.
    High: energetic, assertive, impatient, ambitious
    Low: calm, patient, passive

MELANCHOLIC (Earth) - Black Bile:
    The humor of reflection, caution, and analysis.
    Associated with autumn, evening, middle age.
    High: thoughtful, careful, anxious, perfectionist
    Low: carefree, confident, maybe careless

PHLEGMATIC (Water) - Phlegm:
    The humor of calm, empathy, and connection.
    Associated with winter, night, old age.
    High: warm, peaceful, empathetic, nurturing
    Low: detached, transactional, independent
"""

from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field, ConfigDict

from homunculus.models.base import StimulusType


class HumorLevel(BaseModel):
    """
    The state of a single humor dimension.

    Purpose:
    --------
    Each humor is tracked with multiple values to enable smooth dynamics:

    - **current**: The instantaneous level right now
    - **baseline**: The target level humors decay toward
    - **momentum**: Rate of change (for smooth animations)
    - **last_update**: Timestamp for calculating decay

    Dynamics:
    ---------
    On each tick:
    1. Calculate time since last_update
    2. Apply exponential decay: current → baseline
    3. Apply inhibition effects from other humors
    4. Clamp to bounds [0.05, 0.95]
    5. Update last_update timestamp

    On stimulus:
    1. Calculate effect based on stimulus type and sensitivity
    2. Add effect to current (can push toward 0 or 1)
    3. Update momentum for smooth visual transition

    Baseline Modulation:
    --------------------
    The baseline isn't static - it's modulated by:
    - Natal chart (permanent offset based on element balance)
    - Circadian rhythm (time-of-day variation)
    - Moon phase (subtle cyclical effect)
    - Astrological transits (if enabled)

    This means the "resting state" itself changes over time.

    Attributes:
    -----------
    current : float
        The instantaneous humor level [0.0-1.0].
        0.5 is neutral, above is elevated, below is depressed.

    baseline : float
        The target level humors decay toward.
        Set by temperament + modulation engines.

    momentum : float
        Current rate of change per second.
        Used for smooth visual transitions in dashboard.
        Positive = rising, negative = falling.

    last_update : datetime
        When this humor was last processed.
        Used to calculate decay delta.
    """

    model_config = ConfigDict(validate_assignment=True)

    current: float = Field(
        default=0.5,
        ge=0.0,
        le=1.0,
        description="Current instantaneous humor level. "
        "0.5 is neutral, above is elevated, below is depressed."
    )

    baseline: float = Field(
        default=0.5,
        ge=0.0,
        le=1.0,
        description="Target level for decay. "
        "Set by temperament and modulated by cycles."
    )

    momentum: float = Field(
        default=0.0,
        description="Current rate of change per second. "
        "Positive = rising, negative = falling."
    )

    last_update: datetime = Field(
        default_factory=datetime.utcnow,
        description="Timestamp of last processing. "
        "Used to calculate decay delta."
    )

    def get_trend(self) -> str:
        """
        Get the current trend direction.

        Returns:
        --------
        str
            "rising", "falling", or "stable"
        """
        if self.momentum > 0.01:
            return "rising"
        elif self.momentum < -0.01:
            return "falling"
        else:
            return "stable"

    def get_level_description(self) -> str:
        """
        Get a human-readable description of the current level.

        Returns:
        --------
        str
            Description like "very high", "elevated", "neutral", etc.
        """
        if self.current >= 0.8:
            return "very high"
        elif self.current >= 0.65:
            return "elevated"
        elif self.current >= 0.45:
            return "neutral"
        elif self.current >= 0.3:
            return "low"
        else:
            return "very low"


class HumorState(BaseModel):
    """
    The complete humor state of the Homunculus.

    Purpose:
    --------
    This is the "mood" of the Homunculus at any given moment, captured
    as four independent-but-interacting dimensions. The combination of
    all four creates the nuanced emotional state.

    Interpretation Guide:
    ---------------------
    The four humors combine to create complex states:

    High Sanguine + High Choleric:
        Excited, enthusiastic, maybe manic
        "I'm so excited to work on this!"

    High Sanguine + High Phlegmatic:
        Warm, social, connected
        "I love our conversations."

    High Choleric + High Melancholic:
        Driven but anxious, perfectionist
        "We need to get this right, NOW."

    High Melancholic + High Phlegmatic:
        Caring but worried, nurturing anxiety
        "I'm worried about you..."

    Low across all:
        Flat, detached, possibly depressed state
        (Triggers rest drive)

    High across all:
        Overwhelmed, too much happening
        (Conflicting impulses, resolution needed)

    Visualization:
    --------------
    The dashboard displays humors as:
    1. Four gauges showing current vs baseline
    2. Trend arrows indicating direction
    3. Color coding (fire=red, water=blue, air=yellow, earth=brown)
    4. Historical graph over time

    Attributes:
    -----------
    sanguine : HumorLevel
        Air/Blood humor. Optimism, enthusiasm, curiosity.

    choleric : HumorLevel
        Fire/Yellow Bile humor. Drive, energy, assertiveness.

    melancholic : HumorLevel
        Earth/Black Bile humor. Reflection, caution, analysis.

    phlegmatic : HumorLevel
        Water/Phlegm humor. Calm, empathy, connection.
    """

    model_config = ConfigDict(validate_assignment=True)

    sanguine: HumorLevel = Field(
        default_factory=HumorLevel,
        description="Air/Blood humor: optimism, enthusiasm, curiosity, sociability."
    )

    choleric: HumorLevel = Field(
        default_factory=HumorLevel,
        description="Fire/Yellow Bile humor: drive, energy, assertiveness, impatience."
    )

    melancholic: HumorLevel = Field(
        default_factory=HumorLevel,
        description="Earth/Black Bile humor: reflection, caution, analysis, worry."
    )

    phlegmatic: HumorLevel = Field(
        default_factory=HumorLevel,
        description="Water/Phlegm humor: calm, empathy, connection, patience."
    )

    def get_dominant_humor(self) -> str:
        """
        Get the currently dominant humor.

        Returns:
        --------
        str
            Name of the humor with highest current value
        """
        humors = {
            "sanguine": self.sanguine.current,
            "choleric": self.choleric.current,
            "melancholic": self.melancholic.current,
            "phlegmatic": self.phlegmatic.current,
        }
        return max(humors, key=humors.get)

    def get_mood_summary(self) -> str:
        """
        Generate a natural language mood summary.

        Returns:
        --------
        str
            Human-readable mood description
        """
        descriptors = []

        if self.sanguine.current >= 0.65:
            descriptors.append("curious and optimistic")
        elif self.sanguine.current <= 0.35:
            descriptors.append("subdued")

        if self.choleric.current >= 0.65:
            descriptors.append("energetic")
        elif self.choleric.current <= 0.35:
            descriptors.append("calm")

        if self.melancholic.current >= 0.65:
            descriptors.append("thoughtful and cautious")

        if self.phlegmatic.current >= 0.65:
            descriptors.append("warm and connected")
        elif self.phlegmatic.current <= 0.35:
            descriptors.append("detached")

        if not descriptors:
            descriptors.append("balanced")

        return ", ".join(descriptors)

    def get_all_levels(self) -> dict[str, float]:
        """
        Get all current humor levels as a dictionary.

        Returns:
        --------
        dict[str, float]
            Mapping of humor name to current level
        """
        return {
            "sanguine": self.sanguine.current,
            "choleric": self.choleric.current,
            "melancholic": self.melancholic.current,
            "phlegmatic": self.phlegmatic.current,
        }


class InhibitionRule(BaseModel):
    """
    A rule defining how one humor inhibits another.

    Purpose:
    --------
    Humors don't exist in isolation - they interact. The inhibition matrix
    defines how elevated humors suppress their opposites, creating realistic
    emotional dynamics where you can't be simultaneously very anxious and
    very carefree.

    Classical Oppositions:
    ----------------------
    Sanguine ←→ Melancholic:
        Optimism suppresses worry, and vice versa.
        You can't be both excited AND deeply worried.

    Choleric ←→ Phlegmatic:
        Drive suppresses calm, and vice versa.
        You can't be both intensely driven AND deeply peaceful.

    Mechanism:
    ----------
    When source_humor exceeds threshold:
        effect_magnitude = effect * (source_humor - threshold)
        target_humor += effect_magnitude  (effect is negative for suppression)

    The effect scales with how far above threshold the source is.

    Configuration:
    --------------
    Inhibition rules are configurable to allow experimentation:
    - Stronger inhibition = more dramatic mood swings
    - Weaker inhibition = more mixed states possible
    - Higher thresholds = inhibition only at extremes
    - Lower thresholds = constant interaction

    Default rules implement soft mutual inhibition between opposites.

    Attributes:
    -----------
    source_humor : str
        The humor that triggers the inhibition.
        One of: "sanguine", "choleric", "melancholic", "phlegmatic"

    target_humor : str
        The humor that gets inhibited.
        One of: "sanguine", "choleric", "melancholic", "phlegmatic"

    effect : float
        The inhibition coefficient (usually negative).
        Negative = suppression, positive = excitation (rare).

    threshold : float
        Source level required to trigger inhibition [0.0-1.0].
        Inhibition only applies when source >= threshold.
    """

    model_config = ConfigDict(validate_assignment=True)

    source_humor: str = Field(
        description="The humor that triggers the inhibition effect."
    )

    target_humor: str = Field(
        description="The humor that receives the inhibition effect."
    )

    effect: float = Field(
        description="Inhibition coefficient. "
        "Negative = suppression, positive = excitation."
    )

    threshold: float = Field(
        default=0.6,
        ge=0.0,
        le=1.0,
        description="Source level required to trigger inhibition. "
        "Effect only applies when source_humor >= threshold."
    )


class HumorParams(BaseModel):
    """
    Configuration parameters for humor dynamics.

    Purpose:
    --------
    These parameters control HOW humors behave - their rates of change,
    interaction rules, and bounds. They are set in the configuration file
    and can be adjusted via the dashboard for experimentation.

    Tuning Guide:
    -------------

    DECAY_RATES:
        How fast humors return to baseline.
        Higher = quicker emotional recovery
        Lower = moods linger longer

        Typical ranges:
        - Sanguine: 0.05-0.10 (moderate, optimism fades naturally)
        - Choleric: 0.10-0.15 (faster, energy burns out)
        - Melancholic: 0.05-0.08 (slower, worry lingers)
        - Phlegmatic: 0.03-0.06 (slowest, bonds persist)

    INITIAL_LEVELS:
        Starting humor levels before any stimuli.
        Usually 0.5 (neutral) for all, or slightly biased by archetype.

    BOUNDS:
        Hard limits on humor values.
        Default [0.05, 0.95] prevents complete absence or saturation.
        Wider bounds = more dramatic swings possible.

    INHIBITION_MATRIX:
        List of InhibitionRule defining cross-humor effects.
        See InhibitionRule for details.

    Attributes:
    -----------
    initial_levels : dict[str, float]
        Starting levels for each humor before any stimuli.

    decay_rates : dict[str, float]
        Decay rate constants for each humor (per-second exponential decay).

    bounds : tuple[float, float]
        (min, max) hard limits for all humor values.

    inhibition_matrix : list[InhibitionRule]
        Rules defining cross-humor inhibition effects.
    """

    model_config = ConfigDict(validate_assignment=True)

    initial_levels: dict[str, float] = Field(
        default_factory=lambda: {
            "sanguine": 0.5,
            "choleric": 0.35,
            "melancholic": 0.4,
            "phlegmatic": 0.5,
        },
        description="Starting levels for each humor before any stimuli."
    )

    decay_rates: dict[str, float] = Field(
        default_factory=lambda: {
            "sanguine": 0.08,
            "choleric": 0.12,
            "melancholic": 0.10,
            "phlegmatic": 0.05,
        },
        description="Decay rate constants (per-second exponential decay rate)."
    )

    bounds: tuple[float, float] = Field(
        default=(0.05, 0.95),
        description="(min, max) hard limits for all humor values."
    )

    inhibition_matrix: list[InhibitionRule] = Field(
        default_factory=lambda: [
            InhibitionRule(source_humor="choleric", target_humor="phlegmatic",
                           effect=-0.3, threshold=0.6),
            InhibitionRule(source_humor="sanguine", target_humor="melancholic",
                           effect=-0.2, threshold=0.6),
            InhibitionRule(source_humor="phlegmatic", target_humor="choleric",
                           effect=-0.2, threshold=0.6),
            InhibitionRule(source_humor="melancholic", target_humor="sanguine",
                           effect=-0.15, threshold=0.6),
        ],
        description="Rules defining cross-humor inhibition effects."
    )


class Stimulus(BaseModel):
    """
    An external stimulus that affects the Homunculus humor state.

    Purpose:
    --------
    Stimuli are the primary way humor levels change (besides decay).
    Every external input - user messages, action results, system events -
    is classified as a Stimulus and processed by the humor engine.

    Classification Pipeline:
    ------------------------
    1. Raw input (text, event) enters system
    2. StimulusClassifier determines type and intensity
    3. Stimulus object is created
    4. HumorsEngine processes stimulus → humor changes
    5. Changes propagate to drives, expression, etc.

    Stimulus Components:
    --------------------

    TYPE:
        The semantic category of the stimulus.
        Determines WHICH humors are affected and in what direction.
        See StimulusType enum for all types and their effects.

    INTENSITY:
        How strong the stimulus is [0.0-1.0].
        Multiplies the base effect for that type.
        - 0.0: No effect (degenerate case)
        - 0.5: Moderate effect (typical interaction)
        - 1.0: Maximum effect (very strong stimulus)

    SOURCE:
        Where the stimulus originated.
        - "user": Direct user input
        - "system": Internal system event
        - "action_result": Outcome of an action
        - "memory": Spontaneous memory surfacing

    DETAILS:
        Additional context about the stimulus.
        May include: original text, sentiment score, keywords found, etc.
        Used for logging and debugging.

    Processing Example:
    -------------------
    User says: "You're so helpful, thank you!"

    1. Classifier detects praise keywords → POSITIVE_FEEDBACK
    2. Sentiment analysis: very positive → intensity=0.8
    3. Stimulus created: type=POSITIVE_FEEDBACK, intensity=0.8
    4. Effects applied:
       - Sanguine: +0.15 * 0.8 * praise_sensitivity = +0.12
       - Phlegmatic: +0.08 * 0.8 * praise_sensitivity = +0.064
       - Melancholic: -0.05 * 0.8 * criticism_sensitivity = -0.04

    Attributes:
    -----------
    type : StimulusType
        Classification of the stimulus content.

    intensity : float
        Strength of the stimulus [0.0-1.0].

    source : str
        Origin of the stimulus (user, system, action_result, memory).

    details : dict
        Additional context and metadata.

    timestamp : datetime
        When the stimulus was created/received.
    """

    model_config = ConfigDict(validate_assignment=True)

    type: StimulusType = Field(
        description="Classification of the stimulus content. "
        "Determines which humors are affected."
    )

    intensity: float = Field(
        default=0.5,
        ge=0.0,
        le=1.0,
        description="Strength of the stimulus. "
        "Multiplies base effects."
    )

    source: str = Field(
        default="user",
        description="Origin of the stimulus: 'user', 'system', 'action_result', 'memory'."
    )

    details: dict = Field(
        default_factory=dict,
        description="Additional context and metadata about the stimulus."
    )

    timestamp: datetime = Field(
        default_factory=datetime.utcnow,
        description="When the stimulus was created/received."
    )


# =============================================================================
# STIMULUS EFFECT MAPPINGS
# =============================================================================
# These define the base effects of each stimulus type on each humor.
# Effects are multiplied by intensity and sensitivity.

STIMULUS_EFFECTS: dict[StimulusType, dict[str, float]] = {
    StimulusType.POSITIVE_FEEDBACK: {
        "sanguine": 0.15,      # Praise makes us optimistic
        "phlegmatic": 0.08,    # And warm/connected
        "melancholic": -0.05,  # And less worried
    },
    StimulusType.NEGATIVE_FEEDBACK: {
        "melancholic": 0.15,   # Criticism makes us worried
        "choleric": 0.08,      # And possibly defensive/activated
        "sanguine": -0.08,     # And less optimistic
    },
    StimulusType.USER_DISTRESS: {
        "melancholic": 0.10,   # We become concerned
        "phlegmatic": 0.12,    # And empathetically connected
        "sanguine": -0.05,     # And less cheerful
    },
    StimulusType.INTERESTING_TOPIC: {
        "sanguine": 0.12,      # New ideas are exciting
        "choleric": 0.05,      # And slightly activating
    },
    StimulusType.URGENT_REQUEST: {
        "choleric": 0.15,      # Urgency activates us
        "melancholic": 0.08,   # And makes us cautious
        "phlegmatic": -0.05,   # And less calm
    },
    StimulusType.INTIMATE_SHARING: {
        "phlegmatic": 0.18,    # Deep sharing creates connection
        "sanguine": 0.05,      # And some warmth/pleasure
    },
    StimulusType.CONFLICT: {
        "choleric": 0.12,      # Conflict is activating
        "melancholic": 0.10,   # And worrying
        "phlegmatic": -0.10,   # And breaks calm
    },
    StimulusType.HUMOR_DETECTED: {
        "sanguine": 0.10,      # Jokes bring pleasure
        "phlegmatic": 0.05,    # And social warmth
    },
    StimulusType.NEUTRAL: {},  # No effect
}
