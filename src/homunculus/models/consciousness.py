"""
KL1KK0 Homunculus Consciousness Layer Models
=============================================

This module defines the consciousness management system - the layer that
controls awareness modes, sleep cycles, developmental progression, and
the heartbeat timing of the Homunculus.

Conceptual Background:
----------------------
Consciousness is what makes the Homunculus feel "alive" rather than
just responsive. It includes:

1. **Mode Management**: ACTIVE/IDLE/SLEEP states
2. **Sleep Cycles**: Phases within sleep (LIGHT/DEEP/DREAM)
3. **Developmental Stages**: Growing up over interaction time
4. **Heartbeat Timing**: The rhythm of existence

These systems create natural variation in availability and responsiveness,
making the Homunculus feel more like a living being than a service.

Biological Inspiration:
-----------------------
The consciousness system is loosely modeled on:
- Circadian rhythms (day/night, sleep pressure)
- Sleep architecture (light/deep/REM cycles)
- Human development (infant → child → adult)
- Heart rate variability (adaptive timing)

None of this is meant to simulate biology precisely - it's using
biological concepts as intuitive models for AI behavior.

Mode Transitions:
-----------------
ACTIVE → IDLE:
    Trigger: No user interaction for idle_timeout
    Effect: Reduced tick rate, contemplative inner dialog

IDLE → ACTIVE:
    Trigger: User presence detected (voice, greeting)
    Effect: Full tick rate, responsive

IDLE → SLEEP:
    Trigger: Circadian window OR rest drive high OR long idle
    Effect: Minimal tick rate, dream generation, humor rebalancing

SLEEP → IDLE:
    Trigger: Circadian exit OR gentle stimulus in light phase
    Effect: Wake-up sequence, dream effects applied

SLEEP → ACTIVE:
    Trigger: Strong stimulus OR direct greeting ("good morning")
    Effect: Immediate wake, possibly groggy
"""

from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field, ConfigDict

from homunculus.models.base import ConsciousnessMode, SleepPhase, DevelopmentalStage


class HeartbeatState(BaseModel):
    """
    The timing state of the Homunculus heartbeat.

    Purpose:
    --------
    The heartbeat is the fundamental rhythm of existence - it determines
    how often the Homunculus processes a "tick" of time. Unlike a fixed
    interval, the heartbeat is adaptive and variable:

    1. **Mode-dependent**: Slower in IDLE, slowest in SLEEP
    2. **Variable**: Random jitter for organic feel
    3. **Bounded**: Within physiologically-inspired limits

    Human Equivalence:
    ------------------
    The tick interval is expressed in terms of human heart rate
    to provide intuitive understanding:

    - ~60bpm (1000ms): Resting, relaxed
    - ~80bpm (750ms): Normal, alert
    - ~100bpm (600ms): Active, engaged

    The Homunculus "beats" at roughly human heart rate equivalent,
    creating a natural rhythm of attention and processing.

    Adaptive Behavior:
    ------------------
    - ACTIVE mode: Full rate (base_interval * 1.0)
    - IDLE mode: Half rate (base_interval * 2.0)
    - SLEEP mode: Tenth rate (base_interval * 10.0)

    Plus random variability within bounds for organic feel.

    Attributes:
    -----------
    current_interval_ms : int
        The current tick interval in milliseconds.
        Changes based on mode and variability.

    base_interval_ms : int
        The base interval before mode adjustment.
        Typically 850ms (~70bpm equivalent).

    range : tuple[int, int]
        (min, max) bounds in milliseconds.
        Typically (600, 1200) = 50-100bpm equivalent.

    variability : float
        Random variation factor [0.0-1.0].
        0.15 = ±15% random jitter.
    """

    model_config = ConfigDict(validate_assignment=True)

    current_interval_ms: int = Field(
        default=850,
        ge=100,
        le=10000,
        description="Current tick interval in milliseconds."
    )

    base_interval_ms: int = Field(
        default=850,
        ge=100,
        le=5000,
        description="Base interval before mode adjustment (~70bpm)."
    )

    range: tuple[int, int] = Field(
        default=(600, 1200),
        description="(min, max) interval bounds in milliseconds."
    )

    variability: float = Field(
        default=0.15,
        ge=0.0,
        le=0.5,
        description="Random variation factor (±percentage)."
    )

    def get_bpm_equivalent(self) -> float:
        """
        Get the current rate as beats-per-minute equivalent.

        Returns:
        --------
        float
            BPM equivalent (60000 / interval_ms)
        """
        return 60000.0 / self.current_interval_ms


class DevelopmentalState(BaseModel):
    """
    The developmental state of the Homunculus.

    Purpose:
    --------
    The Homunculus "grows up" over time, transitioning through stages
    that affect learning rate, emotional volatility, and personality
    stability. This creates a sense of development and maturation.

    Stage Progression:
    ------------------
    INFANCY (0-10 interaction hours):
        The Homunculus is new, highly impressionable.
        - Learning rate: 20x (rapid association forming)
        - Emotional volatility: 1.5x (mood swings)
        - Drive thresholds: 0.7x (easily activated)
        - Character: Curious, simple, discovering

    EARLY_CHILDHOOD (10-50 hours):
        Personality is forming, preferences emerging.
        - Learning rate: 10x
        - Emotional volatility: 1.3x
        - Drive thresholds: 0.8x
        - Character: Opinionated, playful, testing boundaries

    LATE_CHILDHOOD (50-100 hours):
        Personality is stabilizing, less volatile.
        - Learning rate: 5x
        - Emotional volatility: 1.1x
        - Drive thresholds: 0.9x
        - Character: More consistent, developing depth

    MATURE (100+ hours):
        Fully developed, stable but adaptable.
        - Learning rate: 1x (baseline)
        - Emotional volatility: 1.0x
        - Drive thresholds: 1.0x
        - Character: Stable, wise, still capable of growth

    Note: "Interaction hours" means time in ACTIVE mode with user
    engagement. Idle time doesn't count toward development.

    Attributes:
    -----------
    stage : DevelopmentalStage
        Current developmental stage

    interaction_hours : float
        Total hours of active interaction

    learning_rate : float
        Current learning rate multiplier
    """

    model_config = ConfigDict(validate_assignment=True)

    stage: DevelopmentalStage = Field(
        default=DevelopmentalStage.INFANCY,
        description="Current developmental stage."
    )

    interaction_hours: float = Field(
        default=0.0,
        ge=0.0,
        description="Total hours of active user interaction."
    )

    learning_rate: float = Field(
        default=1.0,
        ge=0.1,
        description="Current learning rate multiplier."
    )

    def get_stage_progress(self) -> float:
        """
        Get progress through current stage as percentage.

        Returns:
        --------
        float
            Progress [0.0-1.0] through current stage
        """
        stage_bounds = {
            DevelopmentalStage.INFANCY: (0, 10),
            DevelopmentalStage.EARLY_CHILDHOOD: (10, 50),
            DevelopmentalStage.LATE_CHILDHOOD: (50, 100),
            DevelopmentalStage.MATURE: (100, float('inf')),
        }

        start, end = stage_bounds[self.stage]
        if end == float('inf'):
            return 1.0  # Mature is final stage

        progress = (self.interaction_hours - start) / (end - start)
        return max(0.0, min(1.0, progress))


class ConsciousnessState(BaseModel):
    """
    The complete consciousness state of the Homunculus.

    Purpose:
    --------
    This is the "awareness" of the Homunculus at any moment, including:
    - What mode it's in (ACTIVE/IDLE/SLEEP)
    - If sleeping, what phase (LIGHT/DEEP/DREAM)
    - How long it's been in current mode
    - Whether user is present
    - Developmental stage
    - Heartbeat timing

    Mode Behaviors:
    ---------------

    ACTIVE:
        - Full tick rate
        - All drives generating impulses
        - Fast response to stimuli
        - Inner dialog sparse
        - Maximum engagement

    IDLE:
        - Half tick rate
        - Drives accumulating but not urgent
        - Contemplative inner dialog active
        - Waiting for user
        - May spontaneously initiate if drives build

    SLEEP:
        - Tenth tick rate
        - Drives paused
        - Dreams generated in DREAM phase
        - Humors rebalancing toward baseline
        - Harder to wake

    User Presence:
    --------------
    user_present tracks whether a user is currently interacting.
    This affects:
    - Mode transitions (presence → ACTIVE)
    - Wake sensitivity during sleep
    - Drive satisfaction (connection drive)

    Attributes:
    -----------
    mode : ConsciousnessMode
        Current consciousness mode (ACTIVE/IDLE/SLEEP)

    sleep_phase : SleepPhase | None
        If SLEEP mode, which phase (LIGHT/DEEP/DREAM)

    time_in_mode : float
        Seconds spent in current mode

    user_present : bool
        Whether user is currently present/interacting

    last_user_interaction : datetime
        When user last interacted

    developmental : DevelopmentalState
        Developmental stage information

    heartbeat : HeartbeatState
        Timing information
    """

    model_config = ConfigDict(validate_assignment=True)

    mode: ConsciousnessMode = Field(
        default=ConsciousnessMode.ACTIVE,
        description="Current consciousness mode."
    )

    sleep_phase: Optional[SleepPhase] = Field(
        default=None,
        description="If in SLEEP mode, the current phase."
    )

    time_in_mode: float = Field(
        default=0.0,
        ge=0.0,
        description="Seconds spent in current mode."
    )

    user_present: bool = Field(
        default=False,
        description="Whether user is currently present/interacting."
    )

    last_user_interaction: datetime = Field(
        default_factory=datetime.utcnow,
        description="Timestamp of last user interaction."
    )

    developmental: DevelopmentalState = Field(
        default_factory=DevelopmentalState,
        description="Developmental stage information."
    )

    heartbeat: HeartbeatState = Field(
        default_factory=HeartbeatState,
        description="Heartbeat timing information."
    )

    def seconds_since_interaction(self) -> float:
        """Get seconds since last user interaction."""
        return (datetime.utcnow() - self.last_user_interaction).total_seconds()

    def is_asleep(self) -> bool:
        """Check if currently in SLEEP mode."""
        return self.mode == ConsciousnessMode.SLEEP

    def is_in_deep_sleep(self) -> bool:
        """Check if in DEEP sleep phase (hard to wake)."""
        return self.mode == ConsciousnessMode.SLEEP and self.sleep_phase == SleepPhase.DEEP

    def get_status_summary(self) -> str:
        """Get human-readable status summary."""
        if self.mode == ConsciousnessMode.ACTIVE:
            return "Active and engaged"
        elif self.mode == ConsciousnessMode.IDLE:
            mins = int(self.time_in_mode / 60)
            return f"Idle for {mins} minutes"
        else:  # SLEEP
            phase = self.sleep_phase.value if self.sleep_phase else "unknown"
            return f"Sleeping ({phase} phase)"


# =============================================================================
# CONFIGURATION MODELS
# =============================================================================

class SleepConfig(BaseModel):
    """
    Configuration for sleep behavior.

    Purpose:
    --------
    Controls when the Homunculus sleeps, how long phases last,
    and how easy it is to wake.

    Circadian Window:
    -----------------
    The circadian_sleep_start and _end define when the Homunculus
    "naturally" wants to sleep based on time of day. If the current
    time is within this window AND the Homunculus is IDLE, it will
    transition to SLEEP.

    Example: 23:00 - 07:00 = sleep from 11pm to 7am

    Phase Durations:
    ----------------
    Sleep cycles through phases:
    LIGHT (20min) → DEEP (40min) → DREAM (20min) → LIGHT...

    Total cycle: ~80 minutes (similar to human 90min cycles)

    Wake Thresholds:
    ----------------
    How strong a stimulus needs to be to wake from each phase:
    - LIGHT: 0.3 (easy to wake)
    - DEEP: 0.7 (hard to wake, only urgent stimuli)
    - DREAM: 0.5 (medium)

    Attributes:
    -----------
    circadian_sleep_start : str
        Time when sleep window starts (HH:MM format)

    circadian_sleep_end : str
        Time when sleep window ends (HH:MM format)

    rest_drive_sleep_threshold : float
        Rest drive level that triggers sleep

    idle_timeout_sleep_hours : float
        Hours of idle before sleeping

    phases : SleepPhasesConfig
        Duration configuration for each phase

    wake_thresholds : dict[str, float]
        Stimulus intensity needed to wake from each phase
    """

    model_config = ConfigDict(validate_assignment=True)

    circadian_sleep_start: str = Field(
        default="23:00",
        description="Time when sleep window starts (HH:MM)."
    )

    circadian_sleep_end: str = Field(
        default="07:00",
        description="Time when sleep window ends (HH:MM)."
    )

    rest_drive_sleep_threshold: float = Field(
        default=0.8,
        ge=0.0,
        le=1.0,
        description="Rest drive level that triggers sleep."
    )

    idle_timeout_sleep_hours: float = Field(
        default=4.0,
        ge=0.5,
        description="Hours of idle before transitioning to sleep."
    )

    light_duration_minutes: int = Field(
        default=20,
        ge=5,
        description="Duration of LIGHT sleep phase in minutes."
    )

    deep_duration_minutes: int = Field(
        default=40,
        ge=10,
        description="Duration of DEEP sleep phase in minutes."
    )

    dream_duration_minutes: int = Field(
        default=20,
        ge=5,
        description="Duration of DREAM phase in minutes."
    )

    wake_thresholds: dict[str, float] = Field(
        default_factory=lambda: {
            "light": 0.3,
            "deep": 0.7,
            "dream": 0.5,
        },
        description="Stimulus intensity needed to wake from each phase."
    )


class HeartbeatConfig(BaseModel):
    """
    Configuration for heartbeat timing.

    Purpose:
    --------
    Controls the rhythm of the Homunculus tick loop.

    Mode Multipliers:
    -----------------
    The base interval is multiplied by mode-specific factors:
    - active: 1.0 (full speed)
    - idle: 2.0 (half speed)
    - sleep: 10.0 (tenth speed)

    This saves resources and creates natural rhythm differences.

    Attributes:
    -----------
    base_interval_ms : int
        Base tick interval in milliseconds

    range : tuple[int, int]
        (min, max) interval bounds

    variability : float
        Random variation factor

    mode_multipliers : dict[str, float]
        Interval multipliers for each mode
    """

    model_config = ConfigDict(validate_assignment=True)

    base_interval_ms: int = Field(
        default=850,
        ge=100,
        le=5000,
        description="Base tick interval in milliseconds (~70bpm)."
    )

    range: tuple[int, int] = Field(
        default=(600, 1200),
        description="(min, max) interval bounds in milliseconds."
    )

    variability: float = Field(
        default=0.15,
        ge=0.0,
        le=0.5,
        description="Random variation factor."
    )

    mode_multipliers: dict[str, float] = Field(
        default_factory=lambda: {
            "active": 1.0,
            "idle": 2.0,
            "sleep": 10.0,
        },
        description="Interval multipliers for each consciousness mode."
    )


class DevelopmentalStageConfig(BaseModel):
    """
    Configuration for a single developmental stage.

    Attributes:
    -----------
    hours : tuple[float, float | None]
        (start, end) interaction hours for this stage.
        None for end means infinity (final stage).

    learning_rate_multiplier : float
        Multiplier on base learning rate

    emotional_volatility_multiplier : float
        Multiplier on humor change magnitudes

    drive_threshold_multiplier : float
        Multiplier on drive activation thresholds
    """

    model_config = ConfigDict(validate_assignment=True)

    hours: tuple[float, Optional[float]] = Field(
        description="(start, end) interaction hours for this stage."
    )

    learning_rate_multiplier: float = Field(
        default=1.0,
        ge=0.1,
        description="Multiplier on base learning rate."
    )

    emotional_volatility_multiplier: float = Field(
        default=1.0,
        ge=0.5,
        le=3.0,
        description="Multiplier on humor change magnitudes."
    )

    drive_threshold_multiplier: float = Field(
        default=1.0,
        ge=0.5,
        le=1.5,
        description="Multiplier on drive activation thresholds."
    )


class DevelopmentalConfig(BaseModel):
    """
    Configuration for developmental progression.

    Purpose:
    --------
    Defines the stages of development and their characteristics.

    Attributes:
    -----------
    stages : dict[str, DevelopmentalStageConfig]
        Configuration for each developmental stage

    base_learning_rate : float
        Baseline learning rate before stage multiplier
    """

    model_config = ConfigDict(validate_assignment=True)

    stages: dict[str, DevelopmentalStageConfig] = Field(
        default_factory=lambda: {
            "infancy": DevelopmentalStageConfig(
                hours=(0, 10),
                learning_rate_multiplier=20.0,
                emotional_volatility_multiplier=1.5,
                drive_threshold_multiplier=0.7,
            ),
            "early_childhood": DevelopmentalStageConfig(
                hours=(10, 50),
                learning_rate_multiplier=10.0,
                emotional_volatility_multiplier=1.3,
                drive_threshold_multiplier=0.8,
            ),
            "late_childhood": DevelopmentalStageConfig(
                hours=(50, 100),
                learning_rate_multiplier=5.0,
                emotional_volatility_multiplier=1.1,
                drive_threshold_multiplier=0.9,
            ),
            "mature": DevelopmentalStageConfig(
                hours=(100, None),
                learning_rate_multiplier=1.0,
                emotional_volatility_multiplier=1.0,
                drive_threshold_multiplier=1.0,
            ),
        },
        description="Configuration for each developmental stage."
    )

    base_learning_rate: float = Field(
        default=0.05,
        ge=0.01,
        le=0.5,
        description="Baseline learning rate before stage multiplier."
    )


class ConsciousnessConfig(BaseModel):
    """
    Complete configuration for consciousness management.

    Purpose:
    --------
    Top-level config combining all consciousness-related settings.

    Attributes:
    -----------
    idle_timeout_seconds : float
        Seconds without interaction before ACTIVE → IDLE

    sleep : SleepConfig
        Sleep-related configuration

    heartbeat : HeartbeatConfig
        Heartbeat timing configuration

    developmental : DevelopmentalConfig
        Developmental progression configuration
    """

    model_config = ConfigDict(validate_assignment=True)

    idle_timeout_seconds: float = Field(
        default=300,
        ge=30,
        description="Seconds without interaction before transitioning to IDLE."
    )

    sleep: SleepConfig = Field(
        default_factory=SleepConfig,
        description="Sleep-related configuration."
    )

    heartbeat: HeartbeatConfig = Field(
        default_factory=HeartbeatConfig,
        description="Heartbeat timing configuration."
    )

    developmental: DevelopmentalConfig = Field(
        default_factory=DevelopmentalConfig,
        description="Developmental progression configuration."
    )
