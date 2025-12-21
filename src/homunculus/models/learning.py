"""
KL1KK0 Homunculus Learning Models
==================================

This module defines the experience memory and learning system - how the
Homunculus learns from its actions and develops preferences over time.

Learning Philosophy:
--------------------
The Homunculus learns through experience, not programming. It:

1. Takes actions based on drives and impulses
2. Observes outcomes (humor changes, user reactions)
3. Strengthens or weakens action-outcome associations
4. Develops preferences and behavioral patterns

This creates organic, emergent personality development rather than
static, programmed behavior.

Types of Learning:
------------------

Action-Outcome Learning:
    "When I do X, Y happens to my mood"
    Example: "When I tell jokes, my sanguine goes up"

Preference Learning:
    "I prefer X over Y"
    Example: "I prefer discussing science over sports"

Contextual Learning:
    "In context C, action A works better"
    Example: "Humor works better in casual conversations"

Learning Rate:
--------------
Learning rate varies by developmental stage:
- INFANCY: 20x (rapid imprinting)
- EARLY_CHILDHOOD: 10x (fast learning)
- LATE_CHILDHOOD: 5x (moderate)
- MATURE: 1x (stable but adaptive)

This creates a realistic developmental arc where early experiences
have outsized impact, and mature personality is stable but not fixed.

Memory Consolidation:
---------------------
Learning is strengthened during sleep:
- DEEP phase: Memory consolidation
- DREAM phase: Creative recombination

Sleep deprivation (long periods without sleep) may impair learning.
"""

from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field, ConfigDict


class Outcome(BaseModel):
    """
    The outcome of a single action.

    Purpose:
    --------
    Records what happened after an action was taken, enabling
    the Homunculus to learn from experience.

    Tracked Effects:
    ----------------

    humor_deltas:
        How each humor changed after the action.
        Positive = humor increased, negative = decreased.
        Example: {"sanguine": 0.05, "melancholic": -0.02}

    context:
        Situational factors when action occurred.
        - user_mood: User's apparent emotional state
        - time_of_day: When it happened
        - conversation_topic: What was being discussed
        - etc.

    This context enables contextual learning:
    "Jokes work when user seems happy, not when stressed"

    Attributes:
    -----------
    humor_deltas : dict[str, float]
        Changes in humor levels after the action

    context : dict
        Situational factors when action occurred

    timestamp : datetime
        When this outcome was recorded

    drive_satisfied : bool
        Whether the action satisfied the originating drive
    """

    model_config = ConfigDict(validate_assignment=True)

    humor_deltas: dict[str, float] = Field(
        default_factory=dict,
        description="Changes in humor levels after the action."
    )

    context: dict = Field(
        default_factory=dict,
        description="Situational factors when action occurred."
    )

    timestamp: datetime = Field(
        default_factory=datetime.utcnow,
        description="When this outcome was recorded."
    )

    drive_satisfied: bool = Field(
        default=False,
        description="Whether the action satisfied the originating drive."
    )

    def get_net_effect(self) -> float:
        """
        Calculate net positive/negative effect.

        Positive sanguine and phlegmatic are "good".
        Positive melancholic and choleric in excess are "bad".

        Returns overall valence of the outcome.
        """
        good_humors = (
            self.humor_deltas.get("sanguine", 0) +
            self.humor_deltas.get("phlegmatic", 0)
        )
        bad_humors = (
            self.humor_deltas.get("melancholic", 0) +
            self.humor_deltas.get("choleric", 0)
        )
        return good_humors - (bad_humors * 0.5)  # Slightly discount negative


class ActionOutcomeHistory(BaseModel):
    """
    Historical record of outcomes for a specific action type.

    Purpose:
    --------
    Maintains a running history of what happens when a particular
    action is taken, enabling learning through experience.

    Statistics:
    -----------
    The history maintains:
    - Raw outcome records (for detailed analysis)
    - Running averages (for quick lookup)
    - Confidence scores (based on sample size)

    Confidence Calculation:
    -----------------------
    confidence = min(1.0, len(outcomes) / 10)

    With 10+ outcomes, we're confident in the average.
    With fewer, there's more uncertainty.

    Decay:
    ------
    Old outcomes are gradually discounted to allow for:
    - Changing user preferences
    - Contextual learning
    - Forgetting outdated patterns

    Attributes:
    -----------
    action_type : str
        The type of action (e.g., "tell_joke", "ask_question")

    outcomes : list[Outcome]
        Historical outcomes for this action

    average_effects : dict[str, float]
        Running average humor effects

    confidence : float
        Confidence in the averages [0.0-1.0]

    last_executed : datetime | None
        When this action was last taken
    """

    model_config = ConfigDict(validate_assignment=True)

    action_type: str = Field(
        description="The type of action."
    )

    outcomes: list[Outcome] = Field(
        default_factory=list,
        description="Historical outcomes for this action."
    )

    average_effects: dict[str, float] = Field(
        default_factory=dict,
        description="Running average humor effects."
    )

    confidence: float = Field(
        default=0.0,
        ge=0.0,
        le=1.0,
        description="Confidence in the averages based on sample size."
    )

    last_executed: Optional[datetime] = Field(
        default=None,
        description="When this action was last taken."
    )

    success_rate: float = Field(
        default=0.5,
        ge=0.0,
        le=1.0,
        description="Rate of drive satisfaction when taking this action."
    )

    def add_outcome(self, outcome: Outcome, learning_rate: float = 1.0) -> None:
        """
        Add a new outcome and update running statistics.

        Parameters:
        -----------
        outcome : Outcome
            The new outcome to record

        learning_rate : float
            Multiplier on learning (higher = faster adaptation)
        """
        self.outcomes.append(outcome)
        self.last_executed = outcome.timestamp

        # Keep only last 100 outcomes
        if len(self.outcomes) > 100:
            self.outcomes = self.outcomes[-100:]

        # Update running averages
        self._update_averages(learning_rate)

        # Update confidence
        self.confidence = min(1.0, len(self.outcomes) / 10)

        # Update success rate
        successful = sum(1 for o in self.outcomes if o.drive_satisfied)
        self.success_rate = successful / len(self.outcomes)

    def _update_averages(self, learning_rate: float) -> None:
        """Update running average effects."""
        if not self.outcomes:
            return

        # Weight recent outcomes more heavily
        weights = [1.0 + (i * 0.1) for i in range(len(self.outcomes))]
        total_weight = sum(weights)

        new_averages: dict[str, float] = {}
        for humor in ["sanguine", "choleric", "melancholic", "phlegmatic"]:
            weighted_sum = sum(
                o.humor_deltas.get(humor, 0) * w
                for o, w in zip(self.outcomes, weights)
            )
            new_averages[humor] = weighted_sum / total_weight

        # Blend with existing averages based on learning rate
        for humor, new_value in new_averages.items():
            old_value = self.average_effects.get(humor, 0)
            blended = old_value + (new_value - old_value) * learning_rate * 0.1
            self.average_effects[humor] = blended

    def get_expected_effect(self, humor: str) -> float:
        """Get expected effect on a specific humor."""
        return self.average_effects.get(humor, 0)

    def is_positive_action(self) -> bool:
        """Check if this action generally has positive outcomes."""
        net = sum(self.average_effects.values())
        return net > 0


class ExperienceMemory(BaseModel):
    """
    The complete experience memory of the Homunculus.

    Purpose:
    --------
    This is the "learned experience" of the Homunculus - everything
    it has learned from taking actions and observing outcomes.

    Components:
    -----------

    action_outcomes:
        History of outcomes for each action type.
        Used to predict effects of potential actions.

    preferences:
        Learned preferences for topics, styles, etc.
        Emerges from which actions produce positive outcomes.

    significant_events:
        Memorable moments with strong emotional impact.
        High-emotion events are remembered more strongly.

    developmental_log:
        Milestones in development (stage transitions, etc.)

    Usage:
    ------
    The experience memory is consulted when:
    1. Generating impulses (prefer actions with good outcomes)
    2. Selecting actions (choose based on expected effects)
    3. Constructing prompts (incorporate learned preferences)

    Persistence:
    ------------
    Experience memory is persisted with state and survives restarts.
    This ensures the Homunculus doesn't "forget" its experiences.

    Attributes:
    -----------
    action_outcomes : dict[str, ActionOutcomeHistory]
        Outcome history for each action type

    preferences : dict[str, float]
        Learned preferences (positive = likes, negative = dislikes)

    significant_events : list[dict]
        Memorable moments with high emotional impact

    developmental_log : list[dict]
        Milestones and stage transitions
    """

    model_config = ConfigDict(validate_assignment=True)

    action_outcomes: dict[str, ActionOutcomeHistory] = Field(
        default_factory=dict,
        description="Outcome history for each action type."
    )

    preferences: dict[str, float] = Field(
        default_factory=dict,
        description="Learned preferences. Positive = likes, negative = dislikes."
    )

    significant_events: list[dict] = Field(
        default_factory=list,
        description="Memorable moments with high emotional impact."
    )

    developmental_log: list[dict] = Field(
        default_factory=list,
        description="Milestones and stage transitions."
    )

    def record_action_outcome(
        self,
        action_type: str,
        outcome: Outcome,
        learning_rate: float = 1.0
    ) -> None:
        """
        Record an action outcome for learning.

        Parameters:
        -----------
        action_type : str
            The type of action taken

        outcome : Outcome
            The observed outcome

        learning_rate : float
            Multiplier on learning (from developmental stage)
        """
        if action_type not in self.action_outcomes:
            self.action_outcomes[action_type] = ActionOutcomeHistory(
                action_type=action_type
            )

        self.action_outcomes[action_type].add_outcome(outcome, learning_rate)

    def get_action_confidence(self, action_type: str) -> float:
        """Get confidence level for predicting action outcomes."""
        if action_type not in self.action_outcomes:
            return 0.0
        return self.action_outcomes[action_type].confidence

    def get_preferred_actions(self, min_confidence: float = 0.5) -> list[str]:
        """
        Get list of actions with positive expected outcomes.

        Parameters:
        -----------
        min_confidence : float
            Minimum confidence required to include

        Returns:
        --------
        list[str]
            Action types sorted by expected positive effect
        """
        positive_actions = []
        for action_type, history in self.action_outcomes.items():
            if history.confidence >= min_confidence and history.is_positive_action():
                positive_actions.append(action_type)

        # Sort by success rate
        positive_actions.sort(
            key=lambda a: self.action_outcomes[a].success_rate,
            reverse=True
        )
        return positive_actions

    def update_preference(self, topic: str, delta: float, learning_rate: float = 1.0) -> None:
        """
        Update a preference value.

        Parameters:
        -----------
        topic : str
            The topic or subject

        delta : float
            Change to apply (positive = more liked)

        learning_rate : float
            Multiplier on learning
        """
        current = self.preferences.get(topic, 0.0)
        adjusted_delta = delta * learning_rate * 0.1
        self.preferences[topic] = max(-1.0, min(1.0, current + adjusted_delta))

    def add_significant_event(
        self,
        event_type: str,
        description: str,
        emotional_intensity: float
    ) -> None:
        """
        Record a significant event.

        Parameters:
        -----------
        event_type : str
            Category of event

        description : str
            What happened

        emotional_intensity : float
            How emotionally impactful [0.0-1.0]
        """
        self.significant_events.append({
            "type": event_type,
            "description": description,
            "intensity": emotional_intensity,
            "timestamp": datetime.utcnow().isoformat(),
        })

        # Keep only most significant 100 events
        if len(self.significant_events) > 100:
            self.significant_events.sort(key=lambda e: e["intensity"], reverse=True)
            self.significant_events = self.significant_events[:100]

    def log_developmental_milestone(self, milestone_type: str, details: dict) -> None:
        """Record a developmental milestone."""
        self.developmental_log.append({
            "type": milestone_type,
            "details": details,
            "timestamp": datetime.utcnow().isoformat(),
        })
