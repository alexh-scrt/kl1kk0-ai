"""
=============================================================================
HOMUNCULUS - The Living Personality Core
=============================================================================

The Homunculus is the central personality engine for the KL1KK0 AI system.
It provides a continuously-running inner life that generates authentic
personality, mood dynamics, and autonomous motivation.

ARCHITECTURE OVERVIEW:
----------------------

┌─────────────────────────────────────────────────────────────────────────────┐
│                            HOMUNCULUS CORE                                  │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│  ┌─────────────┐     ┌─────────────┐     ┌─────────────┐                   │
│  │   Genesis   │     │ Temperament │     │   Humors    │                   │
│  │  (immutable │     │  (stable    │     │  (dynamic   │                   │
│  │   identity) │     │   traits)   │     │    mood)    │                   │
│  └─────────────┘     └─────────────┘     └─────────────┘                   │
│         │                  │                   │                            │
│         └──────────────────┼───────────────────┘                            │
│                            ▼                                                │
│  ┌─────────────┐     ┌─────────────┐     ┌─────────────┐                   │
│  │   Drives    │────▶│ Impulses    │────▶│ Expression  │────▶ LLM/TTS     │
│  │ (motivation)│     │  (urges)    │     │  (output)   │                   │
│  └─────────────┘     └─────────────┘     └─────────────┘                   │
│         ▲                                       │                           │
│         │            ┌─────────────┐            │                           │
│         └────────────│ Consciousness│◀───────────┘                           │
│                      │ (awareness) │                                        │
│                      └─────────────┘                                        │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘

MODULES:
--------
- models: Pydantic data models for all state
- config: Configuration loading and management
- astrology: Natal chart and celestial calculations
- modifiers: Personality modification system
- persistence: State saving and loading

USAGE:
------
```python
from homunculus import models, config, persistence
from homunculus.astrology import generate_natal_chart
from homunculus.modifiers import apply_all_modifiers

# Load configuration
cfg = config.load_config()

# Create genesis from config
genesis = models.Genesis(
    name=cfg.genesis.name,
    birth_datetime=cfg.genesis.birth_datetime,
    gender=cfg.genesis.gender,
    archetype=cfg.genesis.archetype,
)

# Generate natal chart
natal = generate_natal_chart(genesis.birth_datetime)

# Apply personality modifiers
temperament, dev_mods = apply_all_modifiers(
    cfg.temperament,
    genesis,
)

# Load or create state
state = persistence.load_state() or persistence.create_fresh_state(
    genesis=genesis,
    temperament=temperament,
    humors=cfg.humors,
    drives=cfg.drives,
)
```

=============================================================================
"""

__version__ = "0.1.0"
__author__ = "KL1KK0 Team"

# Re-export key modules for convenient access
from . import models
from . import config
from . import astrology
from . import modifiers
from . import persistence

# Re-export commonly used items
from .models import (
    # Enums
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
    # Core models
    Genesis,
    NatalChart,
    Temperament,
    BigFive,
    StyleParams,
    Sensitivities,
    HumorState,
    HumorLevel,
    DriveState,
    Drive,
    Impulse,
    ConsciousnessState,
    ExpressionVector,
)

from .persistence import (
    HomunculusState,
    StateManager,
    create_fresh_state,
    save_state,
    load_state,
)

from .config import (
    HomunculusConfig,
    load_config,
    save_config,
)

from .astrology import (
    MoonPhase,
    generate_natal_chart,
    calculate_moon_phase,
    is_mercury_retrograde,
    get_current_astrological_state,
)

from .modifiers import (
    apply_all_modifiers,
    apply_archetype_modifiers,
    apply_natal_modifiers,
    apply_drive_modifiers,
    apply_humor_modifiers,
)

__all__ = [
    # Version info
    "__version__",
    "__author__",
    # Modules
    "models",
    "config",
    "astrology",
    "modifiers",
    "persistence",
    # Enums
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
    "MoonPhase",
    # Core models
    "Genesis",
    "NatalChart",
    "Temperament",
    "BigFive",
    "StyleParams",
    "Sensitivities",
    "HumorState",
    "HumorLevel",
    "DriveState",
    "Drive",
    "Impulse",
    "ConsciousnessState",
    "ExpressionVector",
    "HomunculusState",
    # State management
    "StateManager",
    "create_fresh_state",
    "save_state",
    "load_state",
    # Configuration
    "HomunculusConfig",
    "load_config",
    "save_config",
    # Astrology
    "generate_natal_chart",
    "calculate_moon_phase",
    "is_mercury_retrograde",
    "get_current_astrological_state",
    # Modifiers
    "apply_all_modifiers",
    "apply_archetype_modifiers",
    "apply_natal_modifiers",
    "apply_drive_modifiers",
    "apply_humor_modifiers",
]
