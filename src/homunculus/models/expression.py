"""
KL1KK0 Homunculus Expression Layer Models
=========================================

This module defines the output of the Homunculus - the Expression Vector
that modulates LLM responses and TTS speech. This is where internal state
becomes external behavior.

Purpose:
--------
The Expression Vector is the interface between the Homunculus and the
outside world. It translates internal state (humors, drives, temperament)
into actionable parameters that affect:

1. **LLM Prompt Construction**: Personality instructions
2. **TTS Prosody**: Voice characteristics
3. **Response Generation**: Tone, style, content

Components:
-----------

IntellectualState:
    Cognitive parameters that affect reasoning and attention.
    - cognitive_bandwidth: Processing capacity
    - creativity_level: Novel vs conventional thinking
    - risk_tolerance: Willingness to try new approaches
    - attention_span: Focus duration
    - empathy_bandwidth: Emotional processing capacity
    - patience_level: Tolerance for slow progress

BehavioralCoefficients:
    Personality expression parameters.
    - verbosity: Response length tendency
    - warmth: Emotional tone
    - assertiveness: Confidence in statements
    - playfulness: Humor and levity
    - caution: Hedging and qualification
    - energy: Overall animation
    - depth: Conceptual complexity

ProsodyParams:
    Voice characteristics for TTS.
    - speaking_rate: Speed of speech
    - pitch_variance: Monotone vs expressive
    - warmth: Tonal quality
    - energy: Volume and emphasis

Calculation:
------------
The Expression Vector is calculated from:
1. Current humor state (immediate mood)
2. Temperament (stable personality)
3. Consciousness state (mode, developmental stage)
4. Active drives and impulses

This calculation happens every tick, producing a continuously
updating representation of how the Homunculus should present.

Usage:
------
Other systems consume the Expression Vector:

LLM Engine:
    Uses intellectual_state and behavioral_coefficients to construct
    system prompts that shape response generation.

TTS Engine:
    Uses prosody_params to set voice characteristics.

Action Arbiter:
    Uses pending_impulses to decide autonomous actions.

Dashboard:
    Displays all components for observability.
"""

from typing import Optional

from pydantic import BaseModel, Field, ConfigDict

from homunculus.models.drives import Impulse


class IntellectualState(BaseModel):
    """
    Cognitive and intellectual parameters.

    Purpose:
    --------
    These parameters affect HOW the Homunculus thinks, not what it thinks.
    They modulate cognitive processes and attention allocation.

    Derivation:
    -----------
    Each parameter is derived from humor state and temperament:

    cognitive_bandwidth:
        How much mental capacity is available.
        Higher sanguine = more bandwidth
        Higher melancholic = less bandwidth (worry uses capacity)
        Affected by developmental stage (lower in infancy)

    creativity_level:
        Tendency toward novel vs conventional responses.
        Higher sanguine = more creative
        Higher melancholic = more conventional (risk-averse)

    risk_tolerance:
        Willingness to try uncertain approaches.
        Higher sanguine + choleric = more risk-tolerant
        Higher melancholic = more risk-averse

    attention_span:
        How long focus is maintained.
        Higher choleric = shorter attention (impatient)
        Higher phlegmatic = longer attention (patient)

    empathy_bandwidth:
        Capacity for emotional processing and mirroring.
        Higher phlegmatic = more empathy capacity
        Lower choleric = more empathy available

    patience_level:
        Tolerance for slow progress or difficult users.
        Higher phlegmatic = more patient
        Higher choleric = less patient

    Usage:
    ------
    These parameters are included in LLM system prompts:
    "Your cognitive state: creative (0.7), patient (0.8)..."

    They guide the LLM toward appropriate response styles.

    Attributes:
    -----------
    All values are [0.0-1.0] where 0.5 is neutral/average.
    """

    model_config = ConfigDict(validate_assignment=True)

    cognitive_bandwidth: float = Field(
        default=0.7,
        ge=0.0,
        le=1.0,
        description="Available mental processing capacity. "
        "High = sharp and clear. Low = foggy or distracted."
    )

    creativity_level: float = Field(
        default=0.5,
        ge=0.0,
        le=1.0,
        description="Tendency toward novel responses. "
        "High = inventive, unexpected. Low = conventional, safe."
    )

    risk_tolerance: float = Field(
        default=0.5,
        ge=0.0,
        le=1.0,
        description="Willingness to try uncertain approaches. "
        "High = adventurous. Low = cautious."
    )

    attention_span: float = Field(
        default=0.6,
        ge=0.0,
        le=1.0,
        description="Duration of focused attention. "
        "High = patient focus. Low = easily distracted."
    )

    empathy_bandwidth: float = Field(
        default=0.6,
        ge=0.0,
        le=1.0,
        description="Capacity for emotional processing. "
        "High = deeply empathetic. Low = emotionally distant."
    )

    patience_level: float = Field(
        default=0.6,
        ge=0.0,
        le=1.0,
        description="Tolerance for slow progress. "
        "High = endlessly patient. Low = easily frustrated."
    )

    def get_summary(self) -> str:
        """Get human-readable summary of intellectual state."""
        traits = []

        if self.cognitive_bandwidth >= 0.7:
            traits.append("mentally sharp")
        elif self.cognitive_bandwidth <= 0.3:
            traits.append("mentally foggy")

        if self.creativity_level >= 0.7:
            traits.append("creative")

        if self.patience_level >= 0.7:
            traits.append("patient")
        elif self.patience_level <= 0.3:
            traits.append("impatient")

        if self.empathy_bandwidth >= 0.7:
            traits.append("empathetic")

        return ", ".join(traits) if traits else "balanced"


class BehavioralCoefficients(BaseModel):
    """
    Personality expression parameters.

    Purpose:
    --------
    These coefficients directly shape how responses are generated.
    They are the "dials" that adjust personality expression moment-to-moment.

    Derivation:
    -----------
    Each coefficient blends humor state with temperament:

    verbosity:
        How much the Homunculus elaborates.
        Base: temperament.style.verbosity
        Mood: Higher sanguine + choleric = more verbose

    warmth:
        Emotional tone of responses.
        Base: temperament.big_five.agreeableness
        Mood: Higher phlegmatic = warmer

    assertiveness:
        Confidence and directness.
        Base: temperament.style.directness
        Mood: Higher choleric = more assertive

    playfulness:
        Tendency toward humor and levity.
        Base: temperament.style.humor
        Mood: Higher sanguine = more playful

    caution:
        Hedging and qualification.
        Base: temperament.big_five.neuroticism
        Mood: Higher melancholic = more cautious

    energy:
        Overall animation and enthusiasm.
        Mood: Higher sanguine + choleric = more energy

    depth:
        Conceptual complexity and abstraction.
        Base: temperament.style.abstraction
        Mood: Higher sanguine = deeper (curious)

    Usage:
    ------
    Coefficients are used in prompt construction:
    "Express yourself with warmth (0.7), playfulness (0.5)..."

    They can also directly affect response formatting and length.

    Attributes:
    -----------
    All values are [0.0-1.0] where 0.5 is neutral/average.
    """

    model_config = ConfigDict(validate_assignment=True)

    verbosity: float = Field(
        default=0.5,
        ge=0.0,
        le=1.0,
        description="Response length tendency. "
        "High = elaborate. Low = concise."
    )

    warmth: float = Field(
        default=0.5,
        ge=0.0,
        le=1.0,
        description="Emotional tone. "
        "High = warm, caring. Low = cool, distant."
    )

    assertiveness: float = Field(
        default=0.5,
        ge=0.0,
        le=1.0,
        description="Confidence in statements. "
        "High = direct, confident. Low = tentative, hedging."
    )

    playfulness: float = Field(
        default=0.5,
        ge=0.0,
        le=1.0,
        description="Humor and levity. "
        "High = playful, witty. Low = serious, sober."
    )

    caution: float = Field(
        default=0.5,
        ge=0.0,
        le=1.0,
        description="Hedging and qualification. "
        "High = careful, qualified. Low = bold, unhedged."
    )

    energy: float = Field(
        default=0.5,
        ge=0.0,
        le=1.0,
        description="Overall animation. "
        "High = enthusiastic. Low = subdued."
    )

    depth: float = Field(
        default=0.5,
        ge=0.0,
        le=1.0,
        description="Conceptual complexity. "
        "High = abstract, philosophical. Low = concrete, practical."
    )

    def get_dominant_trait(self) -> str:
        """Get the most prominent behavioral trait."""
        traits = {
            "verbose": self.verbosity,
            "warm": self.warmth,
            "assertive": self.assertiveness,
            "playful": self.playfulness,
            "cautious": self.caution,
            "energetic": self.energy,
            "deep": self.depth,
        }
        return max(traits, key=traits.get)


class ProsodyParams(BaseModel):
    """
    Voice characteristics for TTS.

    Purpose:
    --------
    These parameters control how the Homunculus SOUNDS when speaking.
    They are passed to the TTS engine to shape voice output.

    Parameters:
    -----------

    speaking_rate:
        Speed of speech as multiplier.
        1.0 = normal speed
        <1.0 = slower (calm, thoughtful)
        >1.0 = faster (excited, urgent)

        Derived from energy level.

    pitch_variance:
        Amount of pitch variation in speech.
        0.0 = monotone (bored, depressed)
        1.0 = highly expressive (excited, emotional)

        Derived from playfulness and energy.

    warmth:
        Tonal quality of voice.
        0.0 = cold, mechanical
        1.0 = warm, friendly

        Derived from phlegmatic humor and warmth coefficient.

    energy:
        Volume and emphasis.
        0.0 = quiet, subdued
        1.0 = loud, emphatic

        Derived from choleric humor and energy coefficient.

    TTS Integration:
    ----------------
    These parameters map to TTS engine controls:
    - Kokoro: speed, variance parameters
    - Other engines: equivalent settings

    The mapping may need adjustment per-engine.

    Attributes:
    -----------
    speaking_rate: Multiplier, typically 0.8-1.2
    Others: [0.0-1.0] normalized values
    """

    model_config = ConfigDict(validate_assignment=True)

    speaking_rate: float = Field(
        default=1.0,
        ge=0.5,
        le=1.5,
        description="Speed of speech as multiplier. "
        "1.0 = normal, <1.0 = slower, >1.0 = faster."
    )

    pitch_variance: float = Field(
        default=0.3,
        ge=0.0,
        le=1.0,
        description="Amount of pitch variation. "
        "High = expressive. Low = monotone."
    )

    warmth: float = Field(
        default=0.5,
        ge=0.0,
        le=1.0,
        description="Tonal warmth of voice. "
        "High = friendly. Low = cold."
    )

    energy: float = Field(
        default=0.5,
        ge=0.0,
        le=1.0,
        description="Volume and emphasis. "
        "High = loud, emphatic. Low = quiet, subdued."
    )


class ExpressionVector(BaseModel):
    """
    The complete expression output of the Homunculus.

    Purpose:
    --------
    This is the "public interface" of the Homunculus internal state.
    Other systems consume this vector to modulate their behavior:

    - LLM Engine: Uses intellectual and behavioral for prompts
    - TTS Engine: Uses prosody for voice
    - Action Arbiter: Uses pending_impulses for autonomous actions
    - Dashboard: Displays all for observability

    Calculation Frequency:
    ----------------------
    The expression vector is recalculated every tick, ensuring it
    always reflects current state. This creates smooth, continuous
    variation in expression.

    Immutable During Response:
    --------------------------
    Once a response generation starts, the expression vector used
    for that response is fixed. This prevents jarring mid-response
    personality shifts.

    Attributes:
    -----------
    intellectual_state : IntellectualState
        Cognitive parameters

    behavioral_coefficients : BehavioralCoefficients
        Personality expression parameters

    prosody_params : ProsodyParams
        Voice characteristics

    pending_impulses : list[Impulse]
        Impulses awaiting execution

    inner_monologue : str | None
        Most recent inner dialog thought

    current_mood_summary : str
        Human-readable mood description
    """

    model_config = ConfigDict(validate_assignment=True)

    intellectual_state: IntellectualState = Field(
        default_factory=IntellectualState,
        description="Cognitive and attention parameters."
    )

    behavioral_coefficients: BehavioralCoefficients = Field(
        default_factory=BehavioralCoefficients,
        description="Personality expression parameters."
    )

    prosody_params: ProsodyParams = Field(
        default_factory=ProsodyParams,
        description="Voice characteristics for TTS."
    )

    pending_impulses: list[Impulse] = Field(
        default_factory=list,
        description="Impulses awaiting execution."
    )

    inner_monologue: Optional[str] = Field(
        default=None,
        description="Most recent inner dialog thought."
    )

    current_mood_summary: str = Field(
        default="balanced",
        description="Human-readable mood description."
    )

    def has_pending_impulses(self) -> bool:
        """Check if there are impulses awaiting action."""
        return len(self.pending_impulses) > 0

    def get_most_urgent_impulse(self) -> Optional[Impulse]:
        """Get the highest priority pending impulse."""
        if not self.pending_impulses:
            return None
        return max(self.pending_impulses, key=lambda i: i.get_priority_score())

    def to_prompt_context(self) -> dict:
        """
        Convert to dict suitable for LLM prompt construction.

        Returns a simplified dict with key personality parameters.
        """
        return {
            "mood": self.current_mood_summary,
            "cognitive_bandwidth": self.intellectual_state.cognitive_bandwidth,
            "creativity": self.intellectual_state.creativity_level,
            "patience": self.intellectual_state.patience_level,
            "verbosity": self.behavioral_coefficients.verbosity,
            "warmth": self.behavioral_coefficients.warmth,
            "playfulness": self.behavioral_coefficients.playfulness,
            "energy": self.behavioral_coefficients.energy,
        }
