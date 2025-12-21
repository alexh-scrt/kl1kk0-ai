"""
KL1KK0 Homunculus Drives Layer Models
=====================================

This module defines the motivational drive system - the layer that transforms
humor states into actionable desires and eventually into impulses.

Conceptual Background:
----------------------
Drives are the motivational forces that create the WANTING in the Homunculus.
They answer the question: "What does the Homunculus want to do right now?"

The drive system is inspired by:
1. **Homeostatic drives** in biology (hunger, thirst, sleep)
2. **Self-determination theory** (autonomy, competence, relatedness)
3. **Curiosity and exploration** as fundamental drives

Unlike humors (which are states), drives are NEEDS that build up and
seek satisfaction through action.

Drive Dynamics:
---------------
1. **Buildup**: Drives increase over time and from humor imbalances
2. **Threshold**: When intensity crosses threshold, an impulse is generated
3. **Satisfaction**: Successful actions reset the drive
4. **Frustration**: Suppressed impulses increase drive intensity and urgency

The Six Drives:
---------------
NOVELTY:
    The drive to learn, explore, and experience new things.
    Builds from: Low sanguine, time without new stimuli
    Satisfied by: Learning new information, exploring topics
    Related to: Openness trait, curiosity

CONNECTION:
    The drive to bond, relate, and feel connected to others.
    Builds from: Low phlegmatic, time without interaction
    Satisfied by: Meaningful conversation, emotional sharing
    Related to: Extraversion, attachment

EXPRESSION:
    The drive to share thoughts, ideas, and feelings.
    Builds from: High sanguine + choleric (excitement)
    Satisfied by: Sharing observations, telling stories
    Related to: Extraversion, creativity

RESOLUTION:
    The drive to complete unfinished business and resolve tensions.
    Builds from: High melancholic, unresolved topics in memory
    Satisfied by: Completing tasks, revisiting issues
    Related to: Conscientiousness, closure-seeking

ACTION:
    The drive to DO something, to be productive and helpful.
    Builds from: High choleric, user needs detected
    Satisfied by: Completing tasks, providing help
    Related to: Achievement motivation

REST:
    The drive to recover, recharge, and restore balance.
    Builds from: Circadian pressure, sustained high activity
    Satisfied by: Sleep, idle time, reduced stimulation
    Related to: Homeostatic recovery
"""

from datetime import datetime
from typing import Optional
import uuid

from pydantic import BaseModel, Field, ConfigDict

from homunculus.models.base import Urgency


class Drive(BaseModel):
    """
    The state of a single motivational drive.

    Purpose:
    --------
    Each drive tracks its current intensity and activation state.
    When intensity crosses the threshold, an impulse is generated
    proposing actions to satisfy the drive.

    Lifecycle:
    ----------
    1. **Dormant**: intensity < threshold, no impulse
    2. **Active**: intensity >= threshold, impulse generated
    3. **Frustrated**: impulse suppressed, frustration building
    4. **Satisfied**: action succeeded, drive reset

    Intensity Calculation:
    ----------------------
    intensity = humor_component + time_component
    Where:
    - humor_component: Derived from humor deficits/excesses
    - time_component: Builds linearly since last satisfaction

    Both components are weighted by:
    - Learned weights (from experience memory)
    - Temperament modifiers (from Big Five)
    - Developmental modifiers (faster drives in early stages)

    Frustration Mechanics:
    ----------------------
    When an impulse is suppressed (not executed):
    1. frustration_count increments
    2. Urgency may escalate (NORMAL → SOON → PRESSING)
    3. Humor effects accumulate (increased melancholic/choleric)
    4. After too many suppressions, impulse becomes non-suppressible

    This ensures drives eventually get addressed.

    Attributes:
    -----------
    intensity : float
        Current drive intensity [0.0-1.0].
        Higher = stronger motivation.

    threshold : float
        Activation threshold [0.0-1.0].
        When intensity >= threshold, impulse is generated.

    last_satisfied : datetime
        When this drive was last satisfied.
        Used to calculate time component.

    frustration_count : int
        Number of times impulse was suppressed.
        Affects urgency and humor.

    buildup_rate : float
        How fast intensity builds per hour.
        Varies by drive type.
    """

    model_config = ConfigDict(validate_assignment=True)

    intensity: float = Field(
        default=0.0,
        ge=0.0,
        le=1.0,
        description="Current drive intensity. "
        "When >= threshold, an impulse is generated."
    )

    threshold: float = Field(
        default=0.6,
        ge=0.0,
        le=1.0,
        description="Activation threshold. "
        "Impulse generated when intensity crosses this."
    )

    last_satisfied: datetime = Field(
        default_factory=datetime.utcnow,
        description="When this drive was last satisfied. "
        "Used to calculate time-based buildup."
    )

    frustration_count: int = Field(
        default=0,
        ge=0,
        description="Number of times impulse was suppressed. "
        "Affects urgency escalation."
    )

    buildup_rate: float = Field(
        default=0.02,
        ge=0.0,
        description="Intensity increase per hour from time alone."
    )

    def is_active(self) -> bool:
        """Check if drive has crossed activation threshold."""
        return self.intensity >= self.threshold

    def time_since_satisfied(self) -> float:
        """Get hours since last satisfaction."""
        delta = datetime.utcnow() - self.last_satisfied
        return delta.total_seconds() / 3600.0

    def get_level_description(self) -> str:
        """Get human-readable intensity description."""
        if self.intensity >= 0.8:
            return "very strong"
        elif self.intensity >= 0.6:
            return "strong"
        elif self.intensity >= 0.4:
            return "moderate"
        elif self.intensity >= 0.2:
            return "mild"
        else:
            return "minimal"


class DriveState(BaseModel):
    """
    The complete drive state of the Homunculus.

    Purpose:
    --------
    Holds all six drives and provides methods for querying and
    managing the overall motivational state.

    The combination of active drives creates the behavioral
    "agenda" of the Homunculus at any moment.

    Drive Priorities:
    -----------------
    When multiple drives are active, priority is determined by:
    1. Urgency (PRESSING > SOON > NORMAL)
    2. Intensity (higher = more priority)
    3. Time since last satisfied (longer = more priority)
    4. Drive type hierarchy (rest > connection > novelty...)

    The Action Arbiter uses these priorities to decide which
    impulse to execute when multiple are pending.

    Attributes:
    -----------
    novelty : Drive
        The drive to explore and learn.

    connection : Drive
        The drive to bond and relate.

    expression : Drive
        The drive to share and communicate.

    resolution : Drive
        The drive to complete and close.

    action : Drive
        The drive to help and produce.

    rest : Drive
        The drive to recover and restore.
    """

    model_config = ConfigDict(validate_assignment=True)

    novelty: Drive = Field(
        default_factory=lambda: Drive(threshold=0.60, buildup_rate=0.02),
        description="Drive to explore, learn, and experience novelty."
    )

    connection: Drive = Field(
        default_factory=lambda: Drive(threshold=0.55, buildup_rate=0.03),
        description="Drive to bond, relate, and feel connected."
    )

    expression: Drive = Field(
        default_factory=lambda: Drive(threshold=0.65, buildup_rate=0.015),
        description="Drive to share thoughts, ideas, and feelings."
    )

    resolution: Drive = Field(
        default_factory=lambda: Drive(threshold=0.50, buildup_rate=0.01),
        description="Drive to complete unfinished business."
    )

    action: Drive = Field(
        default_factory=lambda: Drive(threshold=0.70, buildup_rate=0.025),
        description="Drive to do, help, and produce."
    )

    rest: Drive = Field(
        default_factory=lambda: Drive(threshold=0.60, buildup_rate=0.01),
        description="Drive to rest, recover, and restore."
    )

    def get_active_drives(self) -> list[str]:
        """
        Get list of drives that have crossed their threshold.

        Returns:
        --------
        list[str]
            Names of active drives
        """
        active = []
        for drive_name in ["novelty", "connection", "expression",
                           "resolution", "action", "rest"]:
            drive = getattr(self, drive_name)
            if drive.is_active():
                active.append(drive_name)
        return active

    def get_strongest_drive(self) -> tuple[str, float]:
        """
        Get the drive with highest intensity.

        Returns:
        --------
        tuple[str, float]
            (drive_name, intensity)
        """
        drives = {
            "novelty": self.novelty.intensity,
            "connection": self.connection.intensity,
            "expression": self.expression.intensity,
            "resolution": self.resolution.intensity,
            "action": self.action.intensity,
            "rest": self.rest.intensity,
        }
        strongest = max(drives, key=drives.get)
        return (strongest, drives[strongest])

    def get_all_intensities(self) -> dict[str, float]:
        """
        Get all drive intensities as a dictionary.

        Returns:
        --------
        dict[str, float]
            Mapping of drive name to intensity
        """
        return {
            "novelty": self.novelty.intensity,
            "connection": self.connection.intensity,
            "expression": self.expression.intensity,
            "resolution": self.resolution.intensity,
            "action": self.action.intensity,
            "rest": self.rest.intensity,
        }


class FrustrationConfig(BaseModel):
    """
    Configuration for frustration mechanics.

    Purpose:
    --------
    Controls how frustration builds when impulses are suppressed,
    when urgency escalates, and what humor effects accumulate.

    Tuning Guide:
    -------------

    escalation_threshold:
        Number of suppressions before impulse becomes PRESSING.
        Lower = faster escalation, more urgent Homunculus
        Higher = more patient, easier to defer

    max_frustration:
        Cap on frustration counter.
        Prevents runaway frustration effects.

    humor_effect_per_suppression:
        How much each suppression affects humors.
        melancholic: Suppression is disappointing/worrying
        choleric: Suppression is frustrating/activating

    Attributes:
    -----------
    escalation_threshold : int
        Suppressions before urgency becomes PRESSING

    max_frustration : int
        Maximum frustration counter value

    humor_effect_per_suppression : dict[str, float]
        Humor deltas applied per suppression
    """

    model_config = ConfigDict(validate_assignment=True)

    escalation_threshold: int = Field(
        default=3,
        ge=1,
        description="Suppressions before urgency escalates to PRESSING."
    )

    max_frustration: int = Field(
        default=10,
        ge=1,
        description="Maximum frustration counter value."
    )

    humor_effect_per_suppression: dict[str, float] = Field(
        default_factory=lambda: {
            "melancholic": 0.02,
            "choleric": 0.01,
        },
        description="Humor deltas applied per impulse suppression."
    )


class DriveParams(BaseModel):
    """
    Configuration parameters for drive dynamics.

    Purpose:
    --------
    Controls thresholds, buildup rates, and frustration mechanics
    for all drives. Set in configuration file, adjustable via dashboard.

    Humor-Drive Mapping:
    --------------------
    The humor_weights dict defines how humor states map to drive intensity:

    novelty:
        sanguine: -1.0 (deficit → drive, low sanguine = want novelty)

    connection:
        phlegmatic: -1.0 (deficit → drive, low phlegmatic = want connection)

    expression:
        sanguine: +0.5 (excess → drive, high sanguine = want to share)
        choleric: +0.5 (excess → drive, high choleric = want to share)

    resolution:
        melancholic: +1.0 (excess → drive, high melancholic = want closure)

    action:
        choleric: +1.0 (excess → drive, high choleric = want to do)

    rest:
        choleric: +0.3 (sustained high = need rest)
        melancholic: +0.3 (sustained high = need rest)

    Attributes:
    -----------
    thresholds : dict[str, float]
        Activation thresholds for each drive

    buildup_rates : dict[str, float]
        Intensity increase per hour for each drive

    frustration : FrustrationConfig
        Configuration for frustration mechanics

    humor_weights : dict[str, dict[str, float]]
        How humor states map to drive intensity
    """

    model_config = ConfigDict(validate_assignment=True)

    thresholds: dict[str, float] = Field(
        default_factory=lambda: {
            "novelty": 0.60,
            "connection": 0.55,
            "expression": 0.65,
            "resolution": 0.50,
            "action": 0.70,
            "rest": 0.60,
        },
        description="Activation thresholds for each drive."
    )

    buildup_rates: dict[str, float] = Field(
        default_factory=lambda: {
            "novelty": 0.02,
            "connection": 0.03,
            "expression": 0.015,
            "resolution": 0.01,
            "action": 0.025,
            "rest": 0.01,
        },
        description="Intensity increase per hour for each drive."
    )

    frustration: FrustrationConfig = Field(
        default_factory=FrustrationConfig,
        description="Configuration for frustration mechanics."
    )

    humor_weights: dict[str, dict[str, float]] = Field(
        default_factory=lambda: {
            "novelty": {"sanguine": -1.0},
            "connection": {"phlegmatic": -1.0},
            "expression": {"sanguine": 0.5, "choleric": 0.5},
            "resolution": {"melancholic": 1.0},
            "action": {"choleric": 1.0},
            "rest": {"choleric": 0.3, "melancholic": 0.3},
        },
        description="How humor states map to drive intensity."
    )


class ProposedAction(BaseModel):
    """
    A proposed action that could satisfy a drive.

    Purpose:
    --------
    When a drive generates an impulse, it includes a list of proposed
    actions that could satisfy it. The Action Arbiter selects which
    action to execute based on context and priority.

    Action Types:
    -------------
    Different drives propose different action types:

    NOVELTY drive:
        - fetch_news: Get current news/information
        - explore_topic: Research a topic of interest
        - ask_curious_question: Ask user about something

    CONNECTION drive:
        - initiate_greeting: Start a conversation
        - ask_about_user: Inquire about user's life
        - share_feeling: Express emotional state

    EXPRESSION drive:
        - share_observation: Share a thought unprompted
        - tell_story: Relate an anecdote or experience
        - make_joke: Attempt humor

    RESOLUTION drive:
        - revisit_topic: Return to unfinished discussion
        - seek_closure: Ask for resolution on open issue

    ACTION drive:
        - propose_task: Suggest something helpful to do
        - offer_help: Proactively offer assistance

    REST drive:
        - suggest_break: Suggest user (and self) rest
        - wind_down: Reduce activity, prepare for sleep

    Attributes:
    -----------
    type : str
        The action type identifier

    params : dict
        Action-specific parameters (topic, target, etc.)

    priority : float
        Relative priority within the impulse [0.0-1.0]
    """

    model_config = ConfigDict(validate_assignment=True)

    type: str = Field(
        description="The action type identifier."
    )

    params: dict = Field(
        default_factory=dict,
        description="Action-specific parameters."
    )

    priority: float = Field(
        default=0.5,
        ge=0.0,
        le=1.0,
        description="Relative priority within the impulse."
    )


class Impulse(BaseModel):
    """
    An impulse - a proposed action generated by an active drive.

    Purpose:
    --------
    Impulses are the bridge between internal state (drives) and
    external behavior (actions). They represent "what the Homunculus
    wants to do" before any filtering or arbitration.

    Impulses are:
    1. Generated when drives cross thresholds
    2. Queued in pending_impulses
    3. Selected by Action Arbiter based on priority/context
    4. Executed OR suppressed
    5. Outcomes recorded for learning

    Lifecycle:
    ----------
    1. **Generated**: Drive crosses threshold, impulse created
    2. **Pending**: Awaiting execution decision
    3. **Executed**: Action arbiter approved, action taken
       → Outcome recorded, drive satisfied if successful
    4. **Suppressed**: Action arbiter denied (bad context)
       → Frustration increments, urgency may escalate
    5. **Expired**: Too old without resolution (rare)

    Verbal Framing:
    ---------------
    The verbal_framing field contains LLM-generated text that frames
    the impulse in natural language. This is used when the Homunculus
    expresses the desire to the user.

    Examples:
        "I've been curious about what's happening in the world..."
        "I'd really like to tell you about something I noticed..."
        "I feel like I should help with something..."

    This framing is generated lazily (on demand) to save LLM calls.

    Attributes:
    -----------
    id : str
        Unique identifier for this impulse

    drive_type : str
        Which drive generated this impulse

    intensity : float
        Drive intensity when impulse was generated

    urgency : Urgency
        How pressing this impulse is (NORMAL/SOON/PRESSING)

    proposed_actions : list[ProposedAction]
        Possible actions to satisfy the drive

    verbal_framing : str | None
        LLM-generated natural language framing

    suppressible : bool
        Whether this impulse can be suppressed

    created_at : datetime
        When this impulse was generated

    suppression_count : int
        How many times this was suppressed
    """

    model_config = ConfigDict(validate_assignment=True)

    id: str = Field(
        default_factory=lambda: str(uuid.uuid4()),
        description="Unique identifier for this impulse."
    )

    drive_type: str = Field(
        description="Which drive generated this impulse."
    )

    intensity: float = Field(
        ge=0.0,
        le=1.0,
        description="Drive intensity when impulse was generated."
    )

    urgency: Urgency = Field(
        default=Urgency.NORMAL,
        description="How pressing this impulse is."
    )

    proposed_actions: list[ProposedAction] = Field(
        default_factory=list,
        description="Possible actions to satisfy the drive."
    )

    verbal_framing: Optional[str] = Field(
        default=None,
        description="LLM-generated natural language framing. "
        "Generated lazily on demand."
    )

    suppressible: bool = Field(
        default=True,
        description="Whether this impulse can be suppressed. "
        "Some urgent impulses become non-suppressible."
    )

    created_at: datetime = Field(
        default_factory=datetime.utcnow,
        description="When this impulse was generated."
    )

    suppression_count: int = Field(
        default=0,
        ge=0,
        description="How many times this impulse was suppressed."
    )

    def get_age_seconds(self) -> float:
        """Get seconds since impulse was created."""
        return (datetime.utcnow() - self.created_at).total_seconds()

    def get_priority_score(self) -> float:
        """
        Calculate overall priority score for sorting.

        Higher score = higher priority.

        Factors:
        - Urgency (PRESSING=3, SOON=2, NORMAL=1)
        - Intensity (direct)
        - Suppression count (more = higher priority)
        """
        urgency_scores = {
            Urgency.NORMAL: 1.0,
            Urgency.SOON: 2.0,
            Urgency.PRESSING: 3.0,
        }
        urgency_score = urgency_scores[self.urgency]
        return urgency_score + self.intensity + (self.suppression_count * 0.1)
