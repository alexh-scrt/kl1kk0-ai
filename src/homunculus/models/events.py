"""
KL1KK0 Homunculus Events Models
================================

This module defines the event system - how state changes and significant
moments are logged, broadcast, and stored for observability.

Purpose:
--------
Events provide transparency into what's happening inside the Homunculus:

1. **Logging**: Record of what happened and when
2. **Broadcasting**: Real-time updates to dashboard via WebSocket
3. **Debugging**: Understanding behavior and tuning
4. **History**: Analyzing patterns over time

Event-Driven Architecture:
--------------------------
The Homunculus uses events to communicate internally:

1. Component changes state
2. Event is generated with details
3. Event is logged to event store
4. Event is broadcast to WebSocket clients
5. Dashboard updates in real-time

This creates loose coupling between components and enables
real-time observability.

Event Categories:
-----------------

Consciousness Events:
    - MODE_TRANSITION: Moved between ACTIVE/IDLE/SLEEP
    - SLEEP_PHASE_CHANGE: Changed sleep phase
    - DEVELOPMENTAL_MILESTONE: Reached new stage

Humor Events:
    - HUMOR_CHANGE: Significant humor level change
    - HUMOR_THRESHOLD_CROSSED: Crossed high/low threshold
    - INHIBITION_TRIGGERED: Cross-humor inhibition occurred

Drive Events:
    - DRIVE_ACTIVATED: Drive crossed threshold
    - DRIVE_SATISFIED: Drive was satisfied
    - FRUSTRATION_ESCALATED: Frustration increased

Impulse Events:
    - IMPULSE_GENERATED: New impulse created
    - IMPULSE_SUPPRESSED: Impulse was denied
    - IMPULSE_EXECUTED: Impulse action taken

Inner Life Events:
    - INNER_DIALOG_GENERATED: New thought created
    - DREAM_GENERATED: Dream was generated

Learning Events:
    - OUTCOME_RECORDED: Action outcome recorded
    - PREFERENCE_UPDATED: Preference changed

Stimulus Events:
    - STIMULUS_RECEIVED: External stimulus processed
"""

from datetime import datetime
from typing import Any, Optional

from pydantic import BaseModel, Field, ConfigDict

from homunculus.models.base import EventType


class Event(BaseModel):
    """
    A single event in the Homunculus system.

    Purpose:
    --------
    Events are the primary mechanism for observability. Every significant
    state change generates an event that is:
    - Logged to the event store
    - Broadcast to WebSocket clients
    - Available for historical analysis

    Event Structure:
    ----------------
    Each event has:
    - type: What kind of event (from EventType enum)
    - data: Event-specific details as a dict
    - timestamp: When it occurred
    - id: Unique identifier

    Data Contents:
    --------------
    The data dict varies by event type:

    MODE_TRANSITION:
        {"from": "active", "to": "idle"}

    HUMOR_CHANGE:
        {"humor": "sanguine", "old": 0.5, "new": 0.7, "delta": 0.2}

    DRIVE_ACTIVATED:
        {"drive": "novelty", "intensity": 0.65, "threshold": 0.6}

    IMPULSE_GENERATED:
        {"impulse_id": "...", "drive_type": "novelty", "urgency": "normal"}

    DREAM_GENERATED:
        {"dream_id": "...", "type": "creative", "summary": "..."}

    WebSocket Broadcasting:
    -----------------------
    Events are serialized to JSON and broadcast:
    {
        "type": "humor_change",
        "timestamp": "2025-01-15T14:32:00Z",
        "data": {"humor": "sanguine", "old": 0.5, "new": 0.7}
    }

    Dashboard clients receive these and update displays in real-time.

    Attributes:
    -----------
    id : str
        Unique identifier for this event

    type : EventType
        Category of event

    data : dict
        Event-specific details

    timestamp : datetime
        When the event occurred

    severity : str
        Importance level: "debug", "info", "warning"
    """

    model_config = ConfigDict(validate_assignment=True)

    id: str = Field(
        default_factory=lambda: str(__import__('uuid').uuid4()),
        description="Unique identifier for this event."
    )

    type: EventType = Field(
        description="Category of event."
    )

    data: dict[str, Any] = Field(
        default_factory=dict,
        description="Event-specific details."
    )

    timestamp: datetime = Field(
        default_factory=datetime.utcnow,
        description="When the event occurred."
    )

    severity: str = Field(
        default="info",
        description="Importance: 'debug', 'info', 'warning'."
    )

    def to_broadcast_dict(self) -> dict:
        """
        Convert to dict for WebSocket broadcast.

        Returns:
        --------
        dict
            JSON-serializable dict for broadcasting
        """
        return {
            "type": self.type.value,
            "timestamp": self.timestamp.isoformat(),
            "data": self.data,
        }

    def get_summary(self) -> str:
        """
        Get human-readable summary of the event.

        Returns:
        --------
        str
            One-line summary of what happened
        """
        summaries = {
            EventType.MODE_TRANSITION: lambda d: f"Mode: {d.get('from')} → {d.get('to')}",
            EventType.SLEEP_PHASE_CHANGE: lambda d: f"Sleep phase: {d.get('from')} → {d.get('to')}",
            EventType.HUMOR_CHANGE: lambda d: f"{d.get('humor')}: {d.get('delta'):+.2f}",
            EventType.DRIVE_ACTIVATED: lambda d: f"Drive activated: {d.get('drive')}",
            EventType.IMPULSE_GENERATED: lambda d: f"Impulse: {d.get('drive_type')}",
            EventType.INNER_DIALOG_GENERATED: lambda d: f"Thought: {d.get('preview', '...')[:30]}...",
            EventType.DREAM_GENERATED: lambda d: f"Dream: {d.get('type')}",
        }

        formatter = summaries.get(self.type, lambda d: str(d))
        return formatter(self.data)


class HumorSnapshot(BaseModel):
    """
    A snapshot of all humor levels at a point in time.

    Purpose:
    --------
    Used for:
    - Historical graphing in dashboard
    - Correlating events with mood state
    - Analyzing mood patterns

    The dashboard uses these to draw the mood history graph.

    Attributes:
    -----------
    timestamp : datetime
        When snapshot was taken

    sanguine : float
        Sanguine level

    choleric : float
        Choleric level

    melancholic : float
        Melancholic level

    phlegmatic : float
        Phlegmatic level
    """

    model_config = ConfigDict(validate_assignment=True)

    timestamp: datetime = Field(
        default_factory=datetime.utcnow,
        description="When snapshot was taken."
    )

    sanguine: float = Field(ge=0.0, le=1.0)
    choleric: float = Field(ge=0.0, le=1.0)
    melancholic: float = Field(ge=0.0, le=1.0)
    phlegmatic: float = Field(ge=0.0, le=1.0)

    def to_dict(self) -> dict[str, float]:
        """Convert to simple dict for graphing."""
        return {
            "sanguine": self.sanguine,
            "choleric": self.choleric,
            "melancholic": self.melancholic,
            "phlegmatic": self.phlegmatic,
        }


class DriveSnapshot(BaseModel):
    """
    A snapshot of all drive intensities at a point in time.

    Purpose:
    --------
    Used for:
    - Tracking drive patterns over time
    - Correlating drives with impulses
    - Dashboard visualization

    Attributes:
    -----------
    timestamp : datetime
        When snapshot was taken

    novelty : float
        Novelty drive intensity

    connection : float
        Connection drive intensity

    expression : float
        Expression drive intensity

    resolution : float
        Resolution drive intensity

    action : float
        Action drive intensity

    rest : float
        Rest drive intensity
    """

    model_config = ConfigDict(validate_assignment=True)

    timestamp: datetime = Field(
        default_factory=datetime.utcnow,
        description="When snapshot was taken."
    )

    novelty: float = Field(ge=0.0, le=1.0)
    connection: float = Field(ge=0.0, le=1.0)
    expression: float = Field(ge=0.0, le=1.0)
    resolution: float = Field(ge=0.0, le=1.0)
    action: float = Field(ge=0.0, le=1.0)
    rest: float = Field(ge=0.0, le=1.0)

    def to_dict(self) -> dict[str, float]:
        """Convert to simple dict for graphing."""
        return {
            "novelty": self.novelty,
            "connection": self.connection,
            "expression": self.expression,
            "resolution": self.resolution,
            "action": self.action,
            "rest": self.rest,
        }


class EventStore(BaseModel):
    """
    Storage for events with history management.

    Purpose:
    --------
    Maintains event history with:
    - Bounded size (doesn't grow forever)
    - Filtering capabilities
    - Time-based queries

    Attributes:
    -----------
    events : list[Event]
        Event history, newest first

    max_size : int
        Maximum number of events to store

    humor_history : list[HumorSnapshot]
        Historical humor snapshots for graphing

    drive_history : list[DriveSnapshot]
        Historical drive snapshots for graphing
    """

    model_config = ConfigDict(validate_assignment=True)

    events: list[Event] = Field(
        default_factory=list,
        description="Event history, newest first."
    )

    max_size: int = Field(
        default=10000,
        ge=100,
        description="Maximum events to store."
    )

    humor_history: list[HumorSnapshot] = Field(
        default_factory=list,
        description="Historical humor snapshots."
    )

    drive_history: list[DriveSnapshot] = Field(
        default_factory=list,
        description="Historical drive snapshots."
    )

    def add_event(self, event: Event) -> None:
        """Add an event to the store."""
        self.events.insert(0, event)

        # Prune if over max size
        if len(self.events) > self.max_size:
            self.events = self.events[:self.max_size]

    def get_events_since(self, since: datetime) -> list[Event]:
        """Get all events since a timestamp."""
        return [e for e in self.events if e.timestamp >= since]

    def get_events_by_type(self, event_type: EventType, limit: int = 100) -> list[Event]:
        """Get events of a specific type."""
        return [e for e in self.events if e.type == event_type][:limit]

    def add_humor_snapshot(self, snapshot: HumorSnapshot) -> None:
        """Add a humor snapshot for history tracking."""
        self.humor_history.append(snapshot)

        # Keep only last 24 hours at 1-minute resolution = ~1440 entries
        if len(self.humor_history) > 1500:
            self.humor_history = self.humor_history[-1440:]

    def add_drive_snapshot(self, snapshot: DriveSnapshot) -> None:
        """Add a drive snapshot for history tracking."""
        self.drive_history.append(snapshot)

        if len(self.drive_history) > 1500:
            self.drive_history = self.drive_history[-1440:]

    def get_humor_history(self, hours: float = 1.0) -> list[HumorSnapshot]:
        """Get humor history for the last N hours."""
        cutoff = datetime.utcnow().timestamp() - (hours * 3600)
        return [s for s in self.humor_history if s.timestamp.timestamp() >= cutoff]

    def get_drive_history(self, hours: float = 1.0) -> list[DriveSnapshot]:
        """Get drive history for the last N hours."""
        cutoff = datetime.utcnow().timestamp() - (hours * 3600)
        return [s for s in self.drive_history if s.timestamp.timestamp() >= cutoff]
