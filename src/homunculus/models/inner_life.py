"""
KL1KK0 Homunculus Inner Life Models
====================================

This module defines the subjective experience of the Homunculus - the
inner dialog, dreams, and the "felt sense" of being.

Philosophical Background:
-------------------------
The inner life is what makes the Homunculus feel truly alive rather than
merely responsive. It includes:

1. **Inner Dialog**: The stream of consciousness, thoughts the Homunculus
   has to itself when not actively engaged.

2. **Dreams**: The surreal experiences during sleep that process memories,
   satisfy drives, and generate creative connections.

These create the sense that the Homunculus has genuine experiences,
not just input-output responses.

Observability:
--------------
While the inner life is "private" to the Homunculus, it is fully observable
via the dashboard for development and debugging purposes. Users can see:
- Recent inner dialog entries
- Dream narratives and their effects
- Triggers for each thought

This transparency is crucial for understanding and tuning behavior.

LLM Integration:
----------------
Both inner dialog and dreams are generated using the LLM, with prompts
that incorporate current humor state, drive levels, and context. This
creates authentic-feeling content that reflects the Homunculus's state.

Fallback Handling:
------------------
If the LLM is unavailable, template-based fallbacks ensure the system
continues functioning with simpler, pre-written content.
"""

from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field, ConfigDict

from homunculus.models.base import DreamType, DialogTrigger


class InnerDialog(BaseModel):
    """
    A single inner dialog thought.

    Purpose:
    --------
    Inner dialog is the Homunculus "thinking to itself" - the internal
    monologue that occurs especially during IDLE mode. It represents
    the subjective experience of the Homunculus.

    Characteristics:
    ----------------
    - Generated periodically during IDLE (every 30-60 seconds)
    - Reflects current humor state and drives
    - Observable via dashboard
    - NOT communicated to user unless chosen

    The content should feel like genuine internal experience:
    - First person perspective
    - Contemplative, wandering quality
    - Emotional tone matching humor state
    - References to drives and interests

    Triggers:
    ---------
    Inner dialog can be triggered by:
    - IDLE_TICK: Regular idle-mode generation
    - DRIVE_THRESHOLD: Drive crossing activation threshold
    - STATE_CHANGE: Significant humor or mode change
    - STIMULUS_RESPONSE: Internal reaction to input
    - MEMORY_SURFACE: Spontaneous memory activation
    - DREAM_RESIDUE: Post-sleep reflection on dreams

    Snapshots:
    ----------
    Each dialog entry includes snapshots of humor and drive state
    when it was generated. This enables:
    - Analyzing what states produce what thoughts
    - Verifying content matches state
    - Debugging and tuning

    Attributes:
    -----------
    id : str
        Unique identifier for this dialog entry

    content : str
        The thought text (first person, contemplative)

    generated_at : datetime
        When this thought was generated

    trigger : DialogTrigger
        What triggered this thought generation

    humor_snapshot : dict[str, float]
        Humor levels when generated

    drive_snapshot : dict[str, float]
        Drive intensities when generated
    """

    model_config = ConfigDict(validate_assignment=True)

    id: str = Field(
        default_factory=lambda: str(__import__('uuid').uuid4()),
        description="Unique identifier for this dialog entry."
    )

    content: str = Field(
        max_length=500,
        description="The thought text. First person, contemplative."
    )

    generated_at: datetime = Field(
        default_factory=datetime.utcnow,
        description="When this thought was generated."
    )

    trigger: DialogTrigger = Field(
        default=DialogTrigger.IDLE_TICK,
        description="What triggered this thought generation."
    )

    humor_snapshot: dict[str, float] = Field(
        default_factory=dict,
        description="Humor levels when this thought was generated."
    )

    drive_snapshot: dict[str, float] = Field(
        default_factory=dict,
        description="Drive intensities when this thought was generated."
    )

    def get_age_seconds(self) -> float:
        """Get seconds since this thought was generated."""
        return (datetime.utcnow() - self.generated_at).total_seconds()


class Dream(BaseModel):
    """
    A dream experienced during sleep.

    Purpose:
    --------
    Dreams are generated during the DREAM phase of sleep and serve
    psychological functions:

    - PROCESSING: Memory consolidation, strengthening important memories
    - WISH_FULFILLMENT: Symbolic satisfaction of suppressed drives
    - ANXIETY: Working through unresolved tensions
    - CREATIVE: Novel recombination of memories for new ideas

    Each dream has effects on the Homunculus's waking state:
    - Humor adjustments
    - Drive satisfaction
    - Memory strengthening

    Narrative Quality:
    ------------------
    Dream narratives are surreal, symbolic, and metaphorical.
    They should feel like actual dreams:
    - Fragmented and non-linear
    - Emotionally evocative
    - Symbolically meaningful
    - Often bizarre or impossible

    Example narratives:
    - "Drifting through conversations that rearranged themselves..."
    - "Searching through rooms for something important..."
    - "Colors became sounds and sounds became shapes..."

    Source Tracking:
    ----------------
    Dreams reference their sources for debugging:
    - source_memories: Memory IDs that contributed
    - source_drives: Drives that influenced content

    Attributes:
    -----------
    id : str
        Unique identifier for this dream

    type : DreamType
        Category of dream (PROCESSING/WISH_FULFILLMENT/ANXIETY/CREATIVE)

    narrative : str
        The dream content/story

    source_memories : list[str]
        Memory IDs that fed into this dream

    source_drives : list[str]
        Drives that influenced this dream

    humor_effects : dict[str, float]
        Humor adjustments to apply on waking

    generated_at : datetime
        When this dream was generated

    sleep_cycle : int
        Which sleep cycle this occurred in
    """

    model_config = ConfigDict(validate_assignment=True)

    id: str = Field(
        default_factory=lambda: str(__import__('uuid').uuid4()),
        description="Unique identifier for this dream."
    )

    type: DreamType = Field(
        description="Category of dream."
    )

    narrative: str = Field(
        max_length=1000,
        description="The dream content/story. Surreal, symbolic."
    )

    source_memories: list[str] = Field(
        default_factory=list,
        description="Memory IDs that fed into this dream."
    )

    source_drives: list[str] = Field(
        default_factory=list,
        description="Drives that influenced this dream."
    )

    humor_effects: dict[str, float] = Field(
        default_factory=dict,
        description="Humor adjustments to apply on waking."
    )

    generated_at: datetime = Field(
        default_factory=datetime.utcnow,
        description="When this dream was generated."
    )

    sleep_cycle: int = Field(
        default=1,
        ge=1,
        description="Which sleep cycle this occurred in."
    )

    def get_effect_summary(self) -> str:
        """Get human-readable summary of dream effects."""
        if not self.humor_effects:
            return "No lasting effects"

        effects = []
        for humor, delta in self.humor_effects.items():
            if delta > 0:
                effects.append(f"+{humor}")
            elif delta < 0:
                effects.append(f"-{humor}")

        return ", ".join(effects) if effects else "Neutral"


class DreamLog(BaseModel):
    """
    Log of dreams from recent sleep periods.

    Purpose:
    --------
    Maintains a history of dreams for:
    - Dashboard display
    - Pattern analysis
    - User curiosity ("What did you dream about?")

    Attributes:
    -----------
    dreams : list[Dream]
        Recent dreams, newest first

    last_sleep_start : datetime | None
        When the most recent sleep began

    last_sleep_end : datetime | None
        When the most recent sleep ended

    total_sleep_cycles : int
        Total sleep cycles completed ever
    """

    model_config = ConfigDict(validate_assignment=True)

    dreams: list[Dream] = Field(
        default_factory=list,
        description="Recent dreams, newest first."
    )

    last_sleep_start: Optional[datetime] = Field(
        default=None,
        description="When the most recent sleep began."
    )

    last_sleep_end: Optional[datetime] = Field(
        default=None,
        description="When the most recent sleep ended."
    )

    total_sleep_cycles: int = Field(
        default=0,
        ge=0,
        description="Total sleep cycles completed."
    )

    def add_dream(self, dream: Dream) -> None:
        """Add a dream to the log, maintaining order."""
        self.dreams.insert(0, dream)
        # Keep only last 50 dreams
        if len(self.dreams) > 50:
            self.dreams = self.dreams[:50]

    def get_recent_dreams(self, count: int = 5) -> list[Dream]:
        """Get the most recent dreams."""
        return self.dreams[:count]

    def get_dreams_by_type(self, dream_type: DreamType) -> list[Dream]:
        """Get all dreams of a specific type."""
        return [d for d in self.dreams if d.type == dream_type]


# =============================================================================
# CONFIGURATION MODELS
# =============================================================================

class DialogConfig(BaseModel):
    """
    Configuration for inner dialog generation.

    Attributes:
    -----------
    idle_interval_seconds : int
        Seconds between dialog generation in IDLE mode

    batch_size : int
        Number of thoughts to pre-generate for caching

    max_length_chars : int
        Maximum character length for a single thought
    """

    model_config = ConfigDict(validate_assignment=True)

    idle_interval_seconds: int = Field(
        default=45,
        ge=10,
        le=300,
        description="Seconds between dialog generation in IDLE mode."
    )

    batch_size: int = Field(
        default=5,
        ge=1,
        le=20,
        description="Number of thoughts to pre-generate."
    )

    max_length_chars: int = Field(
        default=200,
        ge=50,
        le=500,
        description="Maximum length for a single thought."
    )


class DreamsConfig(BaseModel):
    """
    Configuration for dream generation.

    Attributes:
    -----------
    type_weights : dict[str, float]
        Base probability weights for each dream type

    effects : dict[str, dict[str, float]]
        Humor effects for each dream type
    """

    model_config = ConfigDict(validate_assignment=True)

    type_weights: dict[str, float] = Field(
        default_factory=lambda: {
            "processing": 0.4,
            "wish_fulfillment": 0.25,
            "anxiety": 0.15,
            "creative": 0.2,
        },
        description="Base probability weights for each dream type."
    )

    effects: dict[str, dict[str, float]] = Field(
        default_factory=lambda: {
            "processing": {"memory_strengthening": 0.1},
            "wish_fulfillment": {"drive_satisfaction": 0.2},
            "anxiety": {"melancholic": -0.05},  # Resolving anxiety reduces melancholic
            "creative": {"sanguine": 0.05},
        },
        description="Effects of each dream type."
    )


class InnerLifeConfig(BaseModel):
    """
    Complete configuration for inner life systems.

    Attributes:
    -----------
    dialog : DialogConfig
        Inner dialog configuration

    dreams : DreamsConfig
        Dream generation configuration
    """

    model_config = ConfigDict(validate_assignment=True)

    dialog: DialogConfig = Field(
        default_factory=DialogConfig,
        description="Inner dialog configuration."
    )

    dreams: DreamsConfig = Field(
        default_factory=DreamsConfig,
        description="Dream generation configuration."
    )
