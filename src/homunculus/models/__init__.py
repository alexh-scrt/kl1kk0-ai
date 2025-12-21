"""
KL1KK0 Homunculus Data Models Package
=====================================

This package contains all Pydantic data models that define the state and structure
of the Homunculus - the living personality core of KL1KK0.

The models are organized into layers that mirror the conceptual architecture:

1. **Base Models** (base.py):
   - Shared enumerations (Gender, Archetype, ZodiacSign, etc.)
   - Common base classes and type definitions
   - These are the building blocks used across all other model files

2. **Genesis Models** (genesis.py):
   - Immutable identity data set at "birth"
   - Natal chart calculations
   - The foundational, unchangeable aspects of personality

3. **Temperament Models** (temperament.py):
   - Big Five personality traits
   - Communication style parameters
   - Emotional sensitivities
   - Value hierarchies
   - These are stable but configurable via the dashboard

4. **Humors Models** (humors.py):
   - The four classical humors (Sanguine, Choleric, Melancholic, Phlegmatic)
   - Dynamic mood state that changes constantly
   - Inhibition rules between humors
   - Stimulus definitions and effects

5. **Drives Models** (drives.py):
   - Motivational drives (Novelty, Connection, Expression, etc.)
   - Frustration tracking
   - Impulse generation and management

6. **Consciousness Models** (consciousness.py):
   - Consciousness modes (ACTIVE, IDLE, SLEEP)
   - Sleep phases and cycles
   - Developmental stages
   - Heartbeat timing

7. **Inner Life Models** (inner_life.py):
   - Inner dialog/monologue
   - Dream types and narratives
   - The subjective experience of the Homunculus

8. **Expression Models** (expression.py):
   - The output vector consumed by LLM and TTS
   - Intellectual state
   - Behavioral coefficients
   - Prosody parameters

9. **Learning Models** (learning.py):
   - Experience memory
   - Action-outcome associations
   - Learned preferences

10. **Events Models** (events.py):
    - Event types for logging and observability
    - State change notifications

Design Philosophy:
-----------------
- All models use Pydantic v2 for validation and serialization
- Immutable models use `frozen=True` in Config
- All float fields representing normalized values are bounded [0.0, 1.0]
- Timestamps use datetime objects, serialized to ISO format
- UUIDs are used for unique identification of transient objects

Usage:
------
    from homunculus.models import Genesis, Temperament, HumorState
    from homunculus.models.base import Gender, Archetype
"""

# Re-export all models for convenient access
from homunculus.models.base import (
    Gender,
    Archetype,
    ZodiacSign,
    ConsciousnessMode,
    SleepPhase,
    DevelopmentalStage,
    Urgency,
    DreamType,
    DialogTrigger,
    StimulusType,
    EventType,
)

from homunculus.models.genesis import (
    NatalChart,
    Genesis,
)

from homunculus.models.temperament import (
    BigFive,
    StyleParams,
    Sensitivities,
    Temperament,
)

from homunculus.models.humors import (
    HumorLevel,
    HumorState,
    InhibitionRule,
    HumorParams,
    Stimulus,
)

from homunculus.models.drives import (
    Drive,
    DriveState,
    DriveParams,
    FrustrationConfig,
    ProposedAction,
    Impulse,
)

from homunculus.models.consciousness import (
    HeartbeatState,
    DevelopmentalState,
    ConsciousnessState,
    SleepConfig,
    HeartbeatConfig,
    DevelopmentalStageConfig,
    DevelopmentalConfig,
    ConsciousnessConfig,
)

from homunculus.models.inner_life import (
    InnerDialog,
    Dream,
    DreamLog,
    DialogConfig,
    DreamsConfig,
    InnerLifeConfig,
)

from homunculus.models.expression import (
    IntellectualState,
    BehavioralCoefficients,
    ProsodyParams,
    ExpressionVector,
)

from homunculus.models.learning import (
    Outcome,
    ActionOutcomeHistory,
    ExperienceMemory,
)

from homunculus.models.events import (
    Event,
    HumorSnapshot,
    DriveSnapshot,
)

__all__ = [
    # Base enums
    "Gender",
    "Archetype",
    "ZodiacSign",
    "ConsciousnessMode",
    "SleepPhase",
    "DevelopmentalStage",
    "Urgency",
    "DreamType",
    "DialogTrigger",
    "StimulusType",
    "EventType",
    # Genesis
    "NatalChart",
    "Genesis",
    # Temperament
    "BigFive",
    "StyleParams",
    "Sensitivities",
    "Temperament",
    # Humors
    "HumorLevel",
    "HumorState",
    "InhibitionRule",
    "HumorParams",
    "Stimulus",
    # Drives
    "Drive",
    "DriveState",
    "DriveParams",
    "FrustrationConfig",
    "ProposedAction",
    "Impulse",
    # Consciousness
    "HeartbeatState",
    "DevelopmentalState",
    "ConsciousnessState",
    "SleepConfig",
    "HeartbeatConfig",
    "DevelopmentalStageConfig",
    "DevelopmentalConfig",
    "ConsciousnessConfig",
    # Inner Life
    "InnerDialog",
    "Dream",
    "DreamLog",
    "DialogConfig",
    "DreamsConfig",
    "InnerLifeConfig",
    # Expression
    "IntellectualState",
    "BehavioralCoefficients",
    "ProsodyParams",
    "ExpressionVector",
    # Learning
    "Outcome",
    "ActionOutcomeHistory",
    "ExperienceMemory",
    # Events
    "Event",
    "HumorSnapshot",
    "DriveSnapshot",
]
