# KL1KK0 Homunculus: Detailed Implementation Plan

## Document Information
- **Version**: 1.0
- **Date**: December 2025
- **Status**: Ready for Implementation

---

## 1. Implementation Overview

### 1.1 Technology Stack

| Layer         | Technology         | Version | Purpose                        |
| ------------- | ------------------ | ------- | ------------------------------ |
| Language      | Python             | 3.11+   | Primary implementation         |
| Type Checking | Pydantic           | 2.x     | Data validation, serialization |
| Async         | asyncio            | stdlib  | Heartbeat loop, concurrent ops |
| Web Framework | FastAPI            | 0.100+  | Dashboard API                  |
| WebSocket     | fastapi-websockets | -       | Real-time updates              |
| Frontend      | HTML/CSS/JS        | -       | Dashboard UI                   |
| Charting      | Chart.js           | 4.x     | Real-time humor graphs         |
| Astrology     | flatlib or custom  | -       | Natal chart calculation        |
| Logging       | structlog          | -       | Structured logging             |
| Testing       | pytest             | -       | Unit and integration tests     |
| Config        | PyYAML             | -       | Configuration files            |

### 1.2 Project Structure
project root is kl1kk0-ai
source code should reside in kl1kk0-ai/src
```
src/
├── homunculus/
│   ├── __init__.py
│   ├── core.py                      # Main Homunculus class
│   ├── config.py                    # Configuration loading/validation
│   │
│   ├── genesis/
│   │   ├── __init__.py
│   │   ├── models.py                # Genesis data models
│   │   ├── natal_chart.py           # Natal chart calculation
│   │   └── archetypes.py            # Archetype definitions
│   │
│   ├── temperament/
│   │   ├── __init__.py
│   │   ├── models.py                # Temperament data models
│   │   ├── big_five.py              # Big Five operations
│   │   └── modifiers.py             # Gender/archetype modifiers
│   │
│   ├── modulation/
│   │   ├── __init__.py
│   │   ├── astrology.py             # Astrological engine
│   │   ├── circadian.py             # Circadian clock
│   │   └── cycles.py                # Simplified planetary cycles
│   │
│   ├── humors/
│   │   ├── __init__.py
│   │   ├── models.py                # Humor data models
│   │   ├── engine.py                # Humor state management
│   │   ├── decay.py                 # Decay calculations
│   │   ├── inhibition.py            # Inhibition matrix
│   │   └── stimulus.py              # Stimulus processing
│   │
│   ├── drives/
│   │   ├── __init__.py
│   │   ├── models.py                # Drive data models
│   │   ├── engine.py                # Drive calculation
│   │   ├── frustration.py           # Frustration tracking
│   │   └── impulse.py               # Impulse generation
│   │
│   ├── consciousness/
│   │   ├── __init__.py
│   │   ├── models.py                # Consciousness data models
│   │   ├── controller.py            # Mode management
│   │   ├── sleep.py                 # Sleep cycle management
│   │   └── developmental.py         # Developmental stages
│   │
│   ├── inner_life/
│   │   ├── __init__.py
│   │   ├── models.py                # Dialog/Dream data models
│   │   ├── monologue.py             # Inner dialog generation
│   │   ├── dreams.py                # Dream generation
│   │   └── prompts.py               # LLM prompts for generation
│   │
│   ├── expression/
│   │   ├── __init__.py
│   │   ├── models.py                # Expression vector models
│   │   ├── calculator.py            # Vector calculation
│   │   ├── intellectual.py          # Intellectual state
│   │   └── prosody.py               # TTS parameters
│   │
│   ├── learning/
│   │   ├── __init__.py
│   │   ├── models.py                # Experience memory models
│   │   ├── experience.py            # Action-outcome tracking
│   │   └── preferences.py           # Learned preferences
│   │
│   ├── persistence/
│   │   ├── __init__.py
│   │   ├── serializer.py            # State serialization
│   │   └── file_handler.py          # File I/O operations
│   │
│   ├── heartbeat/
│   │   ├── __init__.py
│   │   ├── loop.py                  # Main heartbeat loop
│   │   └── timing.py                # Adaptive timing
│   │
│   └── events/
│       ├── __init__.py
│       ├── models.py                # Event data models
│       ├── logger.py                # Event logging
│       └── history.py               # History management
│
├── dashboard/
│   ├── __init__.py
│   ├── app.py                       # FastAPI application
│   ├── dependencies.py              # Dependency injection
│   │
│   ├── api/
│   │   ├── __init__.py
│   │   ├── state.py                 # State endpoints
│   │   ├── config.py                # Config endpoints
│   │   ├── actions.py               # Action endpoints
│   │   ├── history.py               # History endpoints
│   │   └── websocket.py             # WebSocket handler
│   │
│   ├── static/
│   │   ├── css/
│   │   │   ├── main.css             # Main styles
│   │   │   ├── gauges.css           # Humor gauge styles
│   │   │   └── controls.css         # Slider/control styles
│   │   │
│   │   └── js/
│   │       ├── app.js               # Main application
│   │       ├── websocket.js         # WebSocket client
│   │       ├── state.js             # State management
│   │       ├── gauges.js            # Humor gauge rendering
│   │       ├── charts.js            # History charts
│   │       ├── controls.js          # Slider controls
│   │       └── utils.js             # Utilities
│   │
│   └── templates/
│       ├── base.html                # Base template
│       ├── index.html               # Main dashboard
│       └── partials/
│           ├── genesis.html         # Genesis section
│           ├── humors.html          # Humors section
│           ├── drives.html          # Drives section
│           ├── temperament.html     # Temperament section
│           ├── inner_dialog.html    # Inner dialog section
│           ├── expression.html      # Expression vector section
│           ├── impulses.html        # Pending impulses section
│           ├── dreams.html          # Dream log section
│           ├── simulator.html       # Stimulus simulator
│           └── events.html          # Event log section
│
├── config/
│   ├── default_config.yaml          # Default configuration
│   ├── archetypes/
│   │   ├── sage.yaml
│   │   ├── caregiver.yaml
│   │   ├── explorer.yaml
│   │   ├── creator.yaml
│   │   ├── guardian.yaml
│   │   ├── trickster.yaml
│   │   ├── sovereign.yaml
│   │   └── mystic.yaml
│   └── test_config.yaml             # Test configuration
│
├── tests/
│   ├── __init__.py
│   ├── conftest.py                  # Pytest fixtures
│   │
│   ├── unit/
│   │   ├── test_genesis.py
│   │   ├── test_temperament.py
│   │   ├── test_humors.py
│   │   ├── test_drives.py
│   │   ├── test_consciousness.py
│   │   ├── test_inner_life.py
│   │   ├── test_expression.py
│   │   └── test_learning.py
│   │
│   ├── integration/
│   │   ├── test_tick_cycle.py
│   │   ├── test_stimulus_flow.py
│   │   ├── test_sleep_cycle.py
│   │   └── test_persistence.py
│   │
│   └── api/
│       ├── test_state_endpoints.py
│       ├── test_config_endpoints.py
│       └── test_websocket.py



kl1kk0-ai/
│
├── scripts/
│   ├── run_dashboard.py             # Dashboard launcher
│   ├── run_simulation.py            # Simulation runner
│   └── generate_natal_chart.py      # Natal chart tool
│
├── docs/
│   ├── 01-HIGH-LEVEL-SUMMARY.md
│   ├── 02-HIGH-LEVEL-DESIGN.md
│   └── 03-IMPLEMENTATION-PLAN.md
├── main.py
├── requirements.txt
├── requirements-dev.txt
├── pyproject.toml
├── README.md
└── .gitignore
```

---

## 2. Implementation Phases

### 2.1 Phase Overview

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                        IMPLEMENTATION PHASES                                │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│  Phase 1: Foundation (Week 1)                                               │
│  ════════════════════════════                                               │
│  • Project setup, dependencies                                              │
│  • Data models (Pydantic)                                                   │
│  • Configuration system                                                     │
│  • Genesis layer                                                            │
│  • Basic persistence                                                        │
│                                                                             │
│  Phase 2: Core Dynamics (Week 2)                                            │
│  ═══════════════════════════════                                            │
│  • Temperament layer                                                        │
│  • Humors engine (decay, inhibition)                                        │
│  • Stimulus processing                                                      │
│  • Modulation engines (circadian, astrology)                                │
│                                                                             │
│  Phase 3: Drives & Impulses (Week 3)                                        │
│  ════════════════════════════════════                                       │
│  • Drive calculation engine                                                 │
│  • Frustration tracking                                                     │
│  • Impulse generation                                                       │
│  • Expression vector calculation                                            │
│                                                                             │
│  Phase 4: Consciousness (Week 4)                                            │
│  ═══════════════════════════════                                            │
│  • Consciousness controller                                                 │
│  • Mode transitions                                                         │
│  • Sleep cycle management                                                   │
│  • Developmental stages                                                     │
│  • Heartbeat loop                                                           │
│                                                                             │
│  Phase 5: Inner Life (Week 5)                                               │
│  ════════════════════════════                                               │
│  • Inner dialog generation                                                  │
│  • Dream generation                                                         │
│  • LLM integration for generation                                           │
│  • Experience memory / learning                                             │
│                                                                             │
│  Phase 6: Dashboard Backend (Week 6)                                        │
│  ════════════════════════════════════                                       │
│  • FastAPI application setup                                                │
│  • State endpoints                                                          │
│  • Config endpoints                                                         │
│  • Action endpoints                                                         │
│  • WebSocket handler                                                        │
│                                                                             │
│  Phase 7: Dashboard Frontend (Week 7-8)                                     │
│  ══════════════════════════════════════                                     │
│  • HTML structure                                                           │
│  • CSS styling                                                              │
│  • Real-time gauges                                                         │
│  • Charts and history                                                       │
│  • Controls and sliders                                                     │
│  • WebSocket client                                                         │
│                                                                             │
│  Phase 8: Integration & Testing (Week 9)                                    │
│  ════════════════════════════════════════                                   │
│  • main.py and End-to-end integration                                       │
│  • Comprehensive testing                                                    │
│  • Performance tuning                                                       │
│  • Documentation                                                            │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

---

## 3. Phase 1: Foundation

### 3.1 Tasks

#### 3.1.1 Project Setup
```
Task: Initialize project structure
Priority: P0
Duration: 2 hours

Steps:
1. Create directory structure as specified
2. Initialize git repository
3. Create pyproject.toml with project metadata
4. Create requirements.txt:
   - pydantic
   - pyyaml
   - structlog
   - python-dateutil
5. Create requirements-dev.txt:
   - pytest
   - pytest-asyncio
   - pytest-cov
   - black
   - ruff
   - mypy
6. Create .gitignore
7. Create README.md with project overview

Output:
- Fully initialized project ready for development
```

#### 3.1.2 Base Data Models
```
Task: Create Pydantic base models
Priority: P0
Duration: 4 hours
File: homunculus/models/base.py (create shared base)

Models to create:

# homunculus/genesis/models.py
class Gender(str, Enum):
    MASCULINE = "masculine"
    FEMININE = "feminine"
    NON_BINARY = "non_binary"

class Archetype(str, Enum):
    SAGE = "sage"
    CAREGIVER = "caregiver"
    EXPLORER = "explorer"
    CREATOR = "creator"
    GUARDIAN = "guardian"
    TRICKSTER = "trickster"
    SOVEREIGN = "sovereign"
    MYSTIC = "mystic"

class ZodiacSign(str, Enum):
    ARIES = "aries"
    TAURUS = "taurus"
    # ... all 12 signs

class NatalChart(BaseModel):
    sun_sign: ZodiacSign
    moon_sign: ZodiacSign
    rising_sign: ZodiacSign
    mercury_sign: ZodiacSign
    venus_sign: ZodiacSign
    mars_sign: ZodiacSign
    calculated_at: datetime

class Genesis(BaseModel):
    name: str
    birth_datetime: datetime
    birth_location: tuple[float, float] | None = None
    gender: Gender
    archetype: Archetype
    natal_chart: NatalChart | None = None  # Calculated after birth

    class Config:
        frozen = True  # Immutable after creation

# homunculus/temperament/models.py
class BigFive(BaseModel):
    openness: float = Field(ge=0.0, le=1.0)
    conscientiousness: float = Field(ge=0.0, le=1.0)
    extraversion: float = Field(ge=0.0, le=1.0)
    agreeableness: float = Field(ge=0.0, le=1.0)
    neuroticism: float = Field(ge=0.0, le=1.0)

class StyleParams(BaseModel):
    formality: float = Field(ge=0.0, le=1.0)
    verbosity: float = Field(ge=0.0, le=1.0)
    humor: float = Field(ge=0.0, le=1.0)
    directness: float = Field(ge=0.0, le=1.0)
    abstraction: float = Field(ge=0.0, le=1.0)

class Sensitivities(BaseModel):
    empathy: float = Field(ge=0.0, le=1.0)
    praise: float = Field(ge=0.0, le=1.0)
    criticism: float = Field(ge=0.0, le=1.0)
    novelty: float = Field(ge=0.0, le=1.0)
    conflict: float = Field(ge=0.0, le=1.0)

class Temperament(BaseModel):
    big_five: BigFive
    style: StyleParams
    sensitivities: Sensitivities
    values: list[str] = Field(default_factory=list)

# homunculus/humors/models.py
class HumorLevel(BaseModel):
    current: float = Field(ge=0.0, le=1.0)
    baseline: float = Field(ge=0.0, le=1.0)
    momentum: float = 0.0
    last_update: datetime = Field(default_factory=datetime.utcnow)

class HumorState(BaseModel):
    sanguine: HumorLevel
    choleric: HumorLevel
    melancholic: HumorLevel
    phlegmatic: HumorLevel

class InhibitionRule(BaseModel):
    source_humor: str
    target_humor: str
    effect: float  # Negative = suppression
    threshold: float = 0.6

# Continue for all models as per HLD...

Testing:
- Validate all field constraints
- Test serialization/deserialization
- Test immutability where required
```

#### 3.1.3 Configuration System
```
Task: Implement configuration loading
Priority: P0
Duration: 3 hours
File: homunculus/config.py

Implementation:

class HomunculusConfig(BaseModel):
    genesis: GenesisConfig
    temperament: TemperamentConfig
    humors: HumorConfig
    drives: DriveConfig
    consciousness: ConsciousnessConfig
    heartbeat: HeartbeatConfig
    developmental: DevelopmentalConfig
    inner_life: InnerLifeConfig
    circadian: CircadianConfig
    astrology: AstrologyConfig
    persistence: PersistenceConfig

def load_config(path: str) -> HomunculusConfig:
    """Load configuration from YAML file."""
    with open(path) as f:
        data = yaml.safe_load(f)
    return HomunculusConfig(**data)

def load_archetype_defaults(archetype: Archetype) -> dict:
    """Load archetype-specific defaults."""
    path = f"config/archetypes/{archetype.value}.yaml"
    with open(path) as f:
        return yaml.safe_load(f)

def merge_config_with_archetype(
    config: HomunculusConfig, 
    archetype: Archetype
) -> HomunculusConfig:
    """Merge archetype defaults into config."""
    defaults = load_archetype_defaults(archetype)
    # Deep merge logic
    return merged_config

Testing:
- Load valid config
- Validate against schema
- Test missing required fields
- Test archetype loading and merging
```

#### 3.1.4 Genesis Layer Implementation
```
Task: Implement Genesis layer
Priority: P0
Duration: 4 hours

Files:
- homunculus/genesis/natal_chart.py
- homunculus/genesis/archetypes.py

# natal_chart.py
def calculate_natal_chart(
    birth_datetime: datetime,
    birth_location: tuple[float, float] | None = None
) -> NatalChart:
    """
    Calculate natal chart from birth data.
    
    For POC, use simplified calculation:
    - Sun sign from birth month/day
    - Moon sign from day of lunar cycle
    - Rising from hour of birth
    - Other planets from simplified offsets
    """
    sun_sign = _calculate_sun_sign(birth_datetime)
    moon_sign = _calculate_moon_sign(birth_datetime)
    rising_sign = _calculate_rising_sign(birth_datetime)
    # ... etc
    
    return NatalChart(
        sun_sign=sun_sign,
        moon_sign=moon_sign,
        rising_sign=rising_sign,
        mercury_sign=_calculate_mercury(birth_datetime),
        venus_sign=_calculate_venus(birth_datetime),
        mars_sign=_calculate_mars(birth_datetime),
        calculated_at=datetime.utcnow()
    )

def _calculate_sun_sign(dt: datetime) -> ZodiacSign:
    """Sun sign from birth month and day."""
    # Standard zodiac date ranges
    zodiac_dates = [
        ((3, 21), (4, 19), ZodiacSign.ARIES),
        ((4, 20), (5, 20), ZodiacSign.TAURUS),
        # ... all 12
    ]
    # Find matching sign
    ...

# archetypes.py
ARCHETYPE_MODIFIERS = {
    Archetype.SAGE: {
        "big_five": {
            "openness": 0.2,
            "conscientiousness": 0.1,
            "extraversion": -0.1,
            "neuroticism": -0.1
        },
        "drive_weights": {
            "novelty": 1.3,
            "expression": 1.2,
            "resolution": 1.1
        },
        "style": {
            "abstraction": 0.2,
            "verbosity": 0.1
        }
    },
    # ... all archetypes
}

def apply_archetype_modifiers(
    temperament: Temperament,
    archetype: Archetype
) -> Temperament:
    """Apply archetype-specific modifiers to temperament."""
    modifiers = ARCHETYPE_MODIFIERS[archetype]
    # Apply modifiers, clamp to valid ranges
    return modified_temperament

Testing:
- Verify sun sign calculation for known dates
- Test all zodiac boundaries
- Test archetype modifier application
- Verify values stay within bounds
```

#### 3.1.5 Basic Persistence
```
Task: Implement state serialization
Priority: P0
Duration: 3 hours
File: homunculus/persistence/serializer.py

Implementation:

class HomunculusState(BaseModel):
    """Complete serializable state."""
    genesis: Genesis
    temperament: Temperament
    humor_state: HumorState
    drive_state: DriveState
    consciousness_state: ConsciousnessState
    experience_memory: ExperienceMemory
    inner_life_state: InnerLifeState
    event_log: list[Event]
    
    # Metadata
    version: str = "1.0"
    saved_at: datetime = Field(default_factory=datetime.utcnow)
    interaction_hours: float = 0.0

class StateSerializer:
    """Handles state serialization/deserialization."""
    
    def serialize(self, state: HomunculusState) -> str:
        """Serialize state to JSON string."""
        return state.model_dump_json(indent=2)
    
    def deserialize(self, data: str) -> HomunculusState:
        """Deserialize JSON string to state."""
        return HomunculusState.model_validate_json(data)
    
    def save_to_file(self, state: HomunculusState, path: str) -> None:
        """Save state to file."""
        with open(path, 'w') as f:
            f.write(self.serialize(state))
    
    def load_from_file(self, path: str) -> HomunculusState:
        """Load state from file."""
        with open(path) as f:
            return self.deserialize(f.read())

Testing:
- Serialize/deserialize roundtrip
- Handle missing optional fields
- Version migration (future-proofing)
- File I/O error handling
```

### 3.2 Phase 1 Deliverables

- [ ] Project structure created
- [ ] All base data models implemented with tests
- [ ] Configuration system working
- [ ] Genesis layer complete with natal chart calculation
- [ ] Basic persistence save/load working
- [ ] Unit tests passing for all Phase 1 components

---

## 4. Phase 2: Core Dynamics

### 4.1 Tasks

#### 4.1.1 Temperament Layer
```
Task: Implement Temperament management
Priority: P0
Duration: 3 hours
File: homunculus/temperament/manager.py

Implementation:

class TemperamentManager:
    """Manages temperament configuration and modifiers."""
    
    def __init__(
        self,
        temperament: Temperament,
        genesis: Genesis
    ):
        self.temperament = temperament
        self.genesis = genesis
        self._apply_modifiers()
    
    def _apply_modifiers(self) -> None:
        """Apply gender and archetype modifiers."""
        self.temperament = apply_archetype_modifiers(
            self.temperament, 
            self.genesis.archetype
        )
        self.temperament = apply_gender_modifiers(
            self.temperament,
            self.genesis.gender
        )
    
    def update(self, changes: dict) -> None:
        """Update temperament from dashboard."""
        # Validate changes
        # Apply changes
        # Re-apply modifiers
        pass
    
    def get_sensitivity(self, stimulus_type: str) -> float:
        """Get sensitivity for a stimulus type."""
        return getattr(self.temperament.sensitivities, stimulus_type, 0.5)

# modifiers.py
GENDER_MODIFIERS = {
    Gender.FEMININE: {
        "big_five": {"agreeableness": 0.05, "neuroticism": 0.05},
        "style": {"warmth_baseline": 0.1},
        "sensitivities": {"empathy": 0.1}
    },
    Gender.MASCULINE: {
        "big_five": {"agreeableness": -0.03},
        "style": {"directness": 0.05},
        "sensitivities": {"conflict": -0.05}
    },
    Gender.NON_BINARY: {
        # No modifiers, or custom balanced set
    }
}

Testing:
- Modifier application
- Value clamping
- Update from dashboard
- Sensitivity retrieval
```

#### 4.1.2 Humors Engine
```
Task: Implement Humors engine with decay and inhibition
Priority: P0
Duration: 6 hours

Files:
- homunculus/humors/engine.py
- homunculus/humors/decay.py
- homunculus/humors/inhibition.py

# engine.py
class HumorsEngine:
    """Manages humor state dynamics."""
    
    def __init__(
        self,
        initial_state: HumorState,
        config: HumorConfig,
        temperament: Temperament
    ):
        self.state = initial_state
        self.config = config
        self.temperament = temperament
        self.decay_calculator = DecayCalculator(config.decay_rates)
        self.inhibition_matrix = InhibitionMatrix(config.inhibition_matrix)
        self._history: list[HumorSnapshot] = []
    
    def tick(self, delta_time: float) -> None:
        """
        Advance humor state by delta_time seconds.
        
        1. Apply decay toward baseline
        2. Apply inhibition effects
        3. Clamp to bounds
        4. Record history
        """
        # Decay each humor
        for humor_name in ['sanguine', 'choleric', 'melancholic', 'phlegmatic']:
            humor = getattr(self.state, humor_name)
            new_current = self.decay_calculator.decay(
                current=humor.current,
                baseline=humor.baseline,
                decay_rate=self.config.decay_rates[humor_name],
                delta_time=delta_time
            )
            humor.current = new_current
        
        # Apply inhibition effects
        self.inhibition_matrix.apply(self.state)
        
        # Clamp to bounds
        self._clamp_all()
        
        # Record history
        self._record_history()
    
    def apply_stimulus(self, stimulus: Stimulus) -> dict[str, float]:
        """
        Apply stimulus effects to humors.
        Returns the deltas applied.
        """
        effects = STIMULUS_EFFECTS[stimulus.type]
        deltas = {}
        
        for humor_name, base_effect in effects.items():
            sensitivity = self._get_sensitivity_for_humor(humor_name, stimulus.type)
            delta = base_effect * stimulus.intensity * sensitivity
            
            humor = getattr(self.state, humor_name)
            humor.current = self._clamp(humor.current + delta)
            deltas[humor_name] = delta
        
        return deltas
    
    def update_baselines(self, modulations: dict[str, float]) -> None:
        """Update baselines from astrological/circadian modulation."""
        for humor_name, mod in modulations.items():
            humor = getattr(self.state, humor_name)
            # Baseline is temperament base + modulation
            humor.baseline = self._clamp(
                self.config.initial_levels[humor_name] + mod
            )
    
    def _clamp(self, value: float) -> float:
        return max(self.config.bounds.min, min(self.config.bounds.max, value))

# decay.py
class DecayCalculator:
    """Calculates exponential decay toward baseline."""
    
    def decay(
        self,
        current: float,
        baseline: float,
        decay_rate: float,
        delta_time: float
    ) -> float:
        """
        Exponential decay: new = baseline + (current - baseline) * e^(-rate * dt)
        """
        return baseline + (current - baseline) * math.exp(-decay_rate * delta_time)

# inhibition.py
class InhibitionMatrix:
    """Manages cross-humor inhibition effects."""
    
    def __init__(self, rules: list[InhibitionRule]):
        self.rules = rules
    
    def apply(self, state: HumorState) -> None:
        """Apply all inhibition rules to state."""
        # Calculate all effects first (don't apply during iteration)
        effects = {}
        
        for rule in self.rules:
            source = getattr(state, rule.source_humor)
            if source.current >= rule.threshold:
                target_name = rule.target_humor
                effect = rule.effect * (source.current - rule.threshold)
                effects[target_name] = effects.get(target_name, 0) + effect
        
        # Apply accumulated effects
        for humor_name, effect in effects.items():
            humor = getattr(state, humor_name)
            humor.current += effect

Testing:
- Decay converges to baseline
- Inhibition triggers at threshold
- Multiple inhibition rules combine correctly
- Bounds enforced
- History recorded
```

#### 4.1.3 Stimulus Processing
```
Task: Implement stimulus classification and processing
Priority: P0
Duration: 4 hours
File: homunculus/humors/stimulus.py

Implementation:

class StimulusType(str, Enum):
    POSITIVE_FEEDBACK = "positive_feedback"
    NEGATIVE_FEEDBACK = "negative_feedback"
    USER_DISTRESS = "user_distress"
    INTERESTING_TOPIC = "interesting_topic"
    URGENT_REQUEST = "urgent_request"
    INTIMATE_SHARING = "intimate_sharing"
    CONFLICT = "conflict"
    HUMOR_DETECTED = "humor_detected"
    NEUTRAL = "neutral"

class Stimulus(BaseModel):
    type: StimulusType
    intensity: float = Field(ge=0.0, le=1.0)
    source: str = "user"  # user, system, action_result
    details: dict = Field(default_factory=dict)
    timestamp: datetime = Field(default_factory=datetime.utcnow)

# Effect mappings
STIMULUS_EFFECTS: dict[StimulusType, dict[str, float]] = {
    StimulusType.POSITIVE_FEEDBACK: {
        "sanguine": 0.15,
        "phlegmatic": 0.08,
        "melancholic": -0.05
    },
    StimulusType.NEGATIVE_FEEDBACK: {
        "melancholic": 0.15,
        "choleric": 0.08,
        "sanguine": -0.08
    },
    StimulusType.USER_DISTRESS: {
        "melancholic": 0.10,
        "phlegmatic": 0.12,  # empathy
        "sanguine": -0.05
    },
    StimulusType.INTERESTING_TOPIC: {
        "sanguine": 0.12,
        "choleric": 0.05
    },
    StimulusType.URGENT_REQUEST: {
        "choleric": 0.15,
        "melancholic": 0.08,
        "phlegmatic": -0.05
    },
    StimulusType.INTIMATE_SHARING: {
        "phlegmatic": 0.18,
        "sanguine": 0.05
    },
    StimulusType.CONFLICT: {
        "choleric": 0.12,
        "melancholic": 0.10,
        "phlegmatic": -0.10
    },
    StimulusType.HUMOR_DETECTED: {
        "sanguine": 0.10,
        "phlegmatic": 0.05
    },
    StimulusType.NEUTRAL: {}
}

class StimulusClassifier:
    """Classifies input into stimulus types."""
    
    def __init__(self):
        self.keyword_patterns = self._load_keyword_patterns()
        self.sentiment_classifier = None  # Optional: load ML model
    
    def classify(self, text: str, context: dict = None) -> Stimulus:
        """
        Classify text input into Stimulus.
        
        Uses hybrid approach:
        1. Fast keyword scan
        2. Sentiment analysis
        3. Context clues
        """
        # Keyword scan
        keyword_result = self._keyword_scan(text)
        
        # Sentiment analysis (simple rule-based for POC)
        sentiment = self._analyze_sentiment(text)
        
        # Combine signals
        stimulus_type, intensity = self._combine_signals(
            keyword_result, sentiment, context
        )
        
        return Stimulus(
            type=stimulus_type,
            intensity=intensity,
            details={"text": text[:100], "sentiment": sentiment}
        )
    
    def _keyword_scan(self, text: str) -> tuple[StimulusType | None, float]:
        """Fast keyword-based classification."""
        text_lower = text.lower()
        
        # Praise keywords
        praise_words = ["great", "awesome", "excellent", "good job", "well done", 
                        "amazing", "thank you", "thanks", "helpful", "perfect"]
        if any(word in text_lower for word in praise_words):
            return StimulusType.POSITIVE_FEEDBACK, 0.7
        
        # Criticism keywords
        criticism_words = ["wrong", "bad", "terrible", "awful", "useless",
                          "stupid", "hate", "disappointed"]
        if any(word in text_lower for word in criticism_words):
            return StimulusType.NEGATIVE_FEEDBACK, 0.6
        
        # Urgency keywords
        urgency_words = ["urgent", "asap", "immediately", "now", "hurry",
                        "emergency", "critical"]
        if any(word in text_lower for word in urgency_words):
            return StimulusType.URGENT_REQUEST, 0.8
        
        # ... more patterns
        
        return None, 0.0

Testing:
- Keyword detection accuracy
- Sentiment baseline
- Intensity scaling
- Edge cases (empty, very long)
```

#### 4.1.4 Modulation Engines
```
Task: Implement circadian and astrological modulation
Priority: P1
Duration: 4 hours

Files:
- homunculus/modulation/circadian.py
- homunculus/modulation/astrology.py

# circadian.py
class CircadianClock:
    """Manages time-of-day energy modulation."""
    
    def __init__(self, config: CircadianConfig):
        self.config = config
        self.timezone = pytz.timezone(config.timezone)
        self.energy_curve = self._build_energy_curve(config.energy_curve)
    
    def get_current_energy(self) -> float:
        """Get energy level for current time."""
        now = datetime.now(self.timezone)
        hour = now.hour + now.minute / 60.0
        return self._interpolate_energy(hour)
    
    def get_sleep_pressure(self, hours_awake: float) -> float:
        """Calculate sleep pressure based on time awake."""
        # Simple model: pressure builds linearly
        base_pressure = hours_awake / 16.0  # Full pressure after 16 hours
        
        # Add circadian component
        now = datetime.now(self.timezone)
        circadian_pressure = self._circadian_sleep_component(now)
        
        return min(1.0, base_pressure + circadian_pressure)
    
    def is_sleep_window(self) -> bool:
        """Check if current time is in configured sleep window."""
        now = datetime.now(self.timezone)
        current_time = now.time()
        
        sleep_start = datetime.strptime(
            self.config.sleep.circadian_sleep_start, "%H:%M"
        ).time()
        sleep_end = datetime.strptime(
            self.config.sleep.circadian_sleep_end, "%H:%M"
        ).time()
        
        # Handle overnight window
        if sleep_start > sleep_end:
            return current_time >= sleep_start or current_time <= sleep_end
        return sleep_start <= current_time <= sleep_end

# astrology.py
class AstrologicalEngine:
    """Manages astrological cycle modulation."""
    
    def __init__(self, natal_chart: NatalChart, config: AstrologyConfig):
        self.natal_chart = natal_chart
        self.config = config
    
    def get_current_modulation(self) -> dict[str, float]:
        """
        Calculate current astrological modulation for humor baselines.
        
        Returns dict of humor_name -> modulation value (-0.1 to +0.1)
        """
        if not self.config.enabled:
            return {h: 0.0 for h in ['sanguine', 'choleric', 'melancholic', 'phlegmatic']}
        
        modulations = {
            'sanguine': 0.0,
            'choleric': 0.0,
            'melancholic': 0.0,
            'phlegmatic': 0.0
        }
        
        # Moon phase effect
        if self.config.moon_phase.enabled:
            moon_effect = self._calculate_moon_effect()
            modulations['melancholic'] += moon_effect * 0.5
            modulations['phlegmatic'] += moon_effect * 0.5
        
        # Mercury retrograde effect
        if self.config.mercury_retrograde.enabled:
            if self._is_mercury_retrograde():
                # Slight communication difficulty
                modulations['melancholic'] += 0.05
        
        # Clamp all modulations
        max_effect = self.config.cycle_effects.max_effect
        for key in modulations:
            modulations[key] = max(-max_effect, min(max_effect, modulations[key]))
        
        return modulations
    
    def _calculate_moon_phase(self) -> float:
        """
        Calculate moon phase as 0-1 value.
        0 = new moon, 0.5 = full moon, 1 = new moon again
        """
        # Simplified: lunar cycle is ~29.53 days
        known_new_moon = datetime(2024, 1, 11)  # A known new moon
        now = datetime.utcnow()
        days_since = (now - known_new_moon).days
        phase = (days_since % 29.53) / 29.53
        return phase
    
    def _calculate_moon_effect(self) -> float:
        """
        Moon effect on emotional sensitivity.
        Peaks at full moon (0.5), lowest at new moon (0).
        """
        phase = self._calculate_moon_phase()
        # Sinusoidal effect: peaks at 0.5
        effect = math.sin(phase * 2 * math.pi)
        return effect * self.config.moon_phase.emotional_amplitude
    
    def _is_mercury_retrograde(self) -> bool:
        """
        Simplified mercury retrograde detection.
        Mercury is retrograde ~3 times per year for ~3 weeks.
        """
        # Use predetermined 2025 retrograde periods
        retrograde_periods = [
            (datetime(2025, 3, 15), datetime(2025, 4, 7)),
            (datetime(2025, 7, 18), datetime(2025, 8, 11)),
            (datetime(2025, 11, 9), datetime(2025, 11, 29)),
        ]
        now = datetime.utcnow()
        return any(start <= now <= end for start, end in retrograde_periods)

Testing:
- Energy curve interpolation
- Sleep window detection (including overnight)
- Moon phase calculation
- Retrograde detection
- Modulation bounds
```

### 4.2 Phase 2 Deliverables

- [ ] Temperament manager with modifiers
- [ ] Humors engine with decay
- [ ] Inhibition matrix working
- [ ] Stimulus classification
- [ ] Circadian clock
- [ ] Astrological engine
- [ ] Unit tests for all Phase 2 components

---

## 5. Phase 3: Drives & Impulses

### 5.1 Tasks

#### 5.1.1 Drive Engine
```
Task: Implement drive calculation
Priority: P0
Duration: 5 hours
File: homunculus/drives/engine.py

Implementation:

class DriveEngine:
    """Calculates drive intensities from humor state."""
    
    def __init__(
        self,
        config: DriveConfig,
        temperament: Temperament
    ):
        self.config = config
        self.temperament = temperament
        self.state = self._initialize_state()
        self.frustration_tracker = FrustrationTracker(config.frustration)
    
    def _initialize_state(self) -> DriveState:
        """Initialize all drives at zero."""
        return DriveState(
            novelty=Drive(intensity=0, threshold=self.config.thresholds.novelty),
            connection=Drive(intensity=0, threshold=self.config.thresholds.connection),
            expression=Drive(intensity=0, threshold=self.config.thresholds.expression),
            resolution=Drive(intensity=0, threshold=self.config.thresholds.resolution),
            action=Drive(intensity=0, threshold=self.config.thresholds.action),
            rest=Drive(intensity=0, threshold=self.config.thresholds.rest),
        )
    
    def calculate(
        self,
        humor_state: HumorState,
        time_factors: dict[str, float],
        learned_weights: dict[str, float]
    ) -> DriveState:
        """
        Calculate all drive intensities.
        
        Formula for each drive:
        intensity = (humor_component + time_component) * learned_weight 
                    * temperament_modifier * developmental_modifier
        """
        for drive_name in self.state.__fields__:
            drive = getattr(self.state, drive_name)
            
            # Humor component
            humor_component = self._calculate_humor_component(
                drive_name, humor_state
            )
            
            # Time component
            time_component = self._calculate_time_component(
                drive_name, time_factors.get(drive_name, 0)
            )
            
            # Learned weight (default 1.0)
            learned_weight = learned_weights.get(drive_name, 1.0)
            
            # Temperament modifier
            temp_modifier = self._get_temperament_modifier(drive_name)
            
            # Calculate final intensity
            drive.intensity = min(1.0, max(0.0,
                (humor_component + time_component) * learned_weight * temp_modifier
            ))
        
        return self.state
    
    def _calculate_humor_component(
        self,
        drive_name: str,
        humor_state: HumorState
    ) -> float:
        """Calculate drive intensity from humor deficits/excesses."""
        
        # Drive -> Humor mapping
        drive_humor_map = {
            'novelty': [('sanguine', -1.0)],  # Low sanguine → high novelty drive
            'connection': [('phlegmatic', -1.0)],  # Low phlegmatic → connection need
            'expression': [('sanguine', 0.5), ('choleric', 0.5)],  # High both
            'resolution': [('melancholic', 1.0)],  # High melancholic
            'action': [('choleric', 1.0)],  # High choleric
            'rest': [('choleric', 0.3), ('melancholic', 0.3)]  # Sustained high
        }
        
        mappings = drive_humor_map.get(drive_name, [])
        component = 0.0
        
        for humor_name, direction in mappings:
            humor = getattr(humor_state, humor_name)
            if direction < 0:
                # Deficit-based (low humor → high drive)
                component += (humor.baseline - humor.current) * abs(direction)
            else:
                # Excess-based (high humor → high drive)
                component += (humor.current - 0.5) * direction
        
        return max(0.0, component)
    
    def get_active_drives(self) -> list[str]:
        """Get drives that have crossed their threshold."""
        active = []
        for drive_name in self.state.__fields__:
            drive = getattr(self.state, drive_name)
            if drive.intensity >= drive.threshold:
                active.append(drive_name)
        return active
    
    def satisfy_drive(self, drive_name: str) -> None:
        """Mark drive as satisfied."""
        drive = getattr(self.state, drive_name)
        drive.last_satisfied = datetime.utcnow()
        drive.intensity = 0.0
        self.frustration_tracker.reset(drive_name)

Testing:
- Humor component calculation
- Time component accumulation
- Threshold detection
- Satisfaction reset
```

#### 5.1.2 Frustration Tracking
```
Task: Implement frustration mechanics
Priority: P0
Duration: 2 hours
File: homunculus/drives/frustration.py

Implementation:

class FrustrationTracker:
    """Tracks impulse suppression and frustration."""
    
    def __init__(self, config: FrustrationConfig):
        self.config = config
        self.counts: dict[str, int] = {}
        self.total_suppressed: dict[str, int] = {}
    
    def suppress(self, drive_name: str) -> int:
        """
        Record suppression of drive's impulse.
        Returns new frustration count.
        """
        self.counts[drive_name] = self.counts.get(drive_name, 0) + 1
        self.total_suppressed[drive_name] = self.total_suppressed.get(drive_name, 0) + 1
        return self.counts[drive_name]
    
    def reset(self, drive_name: str) -> None:
        """Reset frustration for satisfied drive."""
        self.counts[drive_name] = 0
    
    def is_urgent(self, drive_name: str) -> bool:
        """Check if frustration has escalated to urgent."""
        return self.counts.get(drive_name, 0) >= self.config.escalation_threshold
    
    def get_humor_effects(self) -> dict[str, float]:
        """
        Get accumulated humor effects from frustration.
        Frustration increases melancholic and choleric.
        """
        total_frustration = sum(self.counts.values())
        return {
            'melancholic': total_frustration * self.config.humor_effect_per_suppression.melancholic,
            'choleric': total_frustration * self.config.humor_effect_per_suppression.choleric
        }

Testing:
- Suppression counting
- Urgency escalation
- Reset on satisfaction
- Humor effect calculation
```

#### 5.1.3 Impulse Generation
```
Task: Implement impulse generation
Priority: P0
Duration: 4 hours
File: homunculus/drives/impulse.py

Implementation:

class Urgency(str, Enum):
    NORMAL = "normal"
    SOON = "soon"
    PRESSING = "pressing"

class ProposedAction(BaseModel):
    type: str
    params: dict = Field(default_factory=dict)
    priority: float = 0.5

class Impulse(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    drive_type: str
    intensity: float
    urgency: Urgency
    proposed_actions: list[ProposedAction]
    verbal_framing: str | None = None  # LLM-generated, lazy
    suppressible: bool = True
    created_at: datetime = Field(default_factory=datetime.utcnow)
    suppression_count: int = 0

# Action proposals for each drive type
DRIVE_ACTIONS = {
    'novelty': [
        ProposedAction(type='fetch_news', params={'topic': 'general'}, priority=0.8),
        ProposedAction(type='explore_topic', params={}, priority=0.6),
        ProposedAction(type='ask_curious_question', params={}, priority=0.5),
    ],
    'connection': [
        ProposedAction(type='initiate_greeting', params={}, priority=0.9),
        ProposedAction(type='ask_about_user', params={}, priority=0.7),
        ProposedAction(type='share_feeling', params={}, priority=0.5),
    ],
    'expression': [
        ProposedAction(type='share_observation', params={}, priority=0.8),
        ProposedAction(type='tell_story', params={}, priority=0.6),
        ProposedAction(type='make_joke', params={}, priority=0.4),
    ],
    'resolution': [
        ProposedAction(type='revisit_topic', params={}, priority=0.9),
        ProposedAction(type='seek_closure', params={}, priority=0.7),
    ],
    'action': [
        ProposedAction(type='propose_task', params={}, priority=0.8),
        ProposedAction(type='offer_help', params={}, priority=0.7),
    ],
    'rest': [
        ProposedAction(type='suggest_break', params={}, priority=0.8),
        ProposedAction(type='wind_down', params={}, priority=0.6),
    ],
}

class ImpulseGenerator:
    """Generates impulses from active drives."""
    
    def __init__(self, frustration_tracker: FrustrationTracker):
        self.frustration_tracker = frustration_tracker
        self.pending: list[Impulse] = []
    
    def generate(
        self,
        active_drives: list[str],
        drive_state: DriveState,
        learned_preferences: dict[str, list[str]] = None
    ) -> list[Impulse]:
        """
        Generate impulses for active drives.
        """
        new_impulses = []
        
        for drive_name in active_drives:
            # Check if we already have pending impulse for this drive
            existing = [i for i in self.pending if i.drive_type == drive_name]
            if existing:
                continue
            
            drive = getattr(drive_state, drive_name)
            
            # Get proposed actions
            actions = self._get_actions(drive_name, learned_preferences)
            
            # Calculate urgency
            urgency = self._calculate_urgency(drive_name, drive.intensity)
            
            impulse = Impulse(
                drive_type=drive_name,
                intensity=drive.intensity,
                urgency=urgency,
                proposed_actions=actions,
                suppressible=drive_name != 'rest'  # Rest is always suppressible
            )
            
            new_impulses.append(impulse)
            self.pending.append(impulse)
        
        return new_impulses
    
    def _calculate_urgency(self, drive_name: str, intensity: float) -> Urgency:
        """Calculate urgency from intensity and frustration."""
        if self.frustration_tracker.is_urgent(drive_name):
            return Urgency.PRESSING
        if intensity > 0.8:
            return Urgency.SOON
        return Urgency.NORMAL
    
    def suppress(self, impulse_id: str) -> None:
        """Suppress an impulse."""
        for impulse in self.pending:
            if impulse.id == impulse_id:
                impulse.suppression_count += 1
                self.frustration_tracker.suppress(impulse.drive_type)
                # Don't remove - let it build frustration
                break
    
    def remove(self, impulse_id: str) -> None:
        """Remove impulse (after execution or expiry)."""
        self.pending = [i for i in self.pending if i.id != impulse_id]
    
    def get_pending(self) -> list[Impulse]:
        """Get all pending impulses, sorted by urgency and intensity."""
        return sorted(
            self.pending,
            key=lambda i: (
                {'pressing': 0, 'soon': 1, 'normal': 2}[i.urgency.value],
                -i.intensity
            )
        )

Testing:
- Impulse generation for active drives
- Urgency calculation
- Suppression tracking
- Pending list management
```

#### 5.1.4 Expression Vector Calculator
```
Task: Implement expression vector calculation
Priority: P0
Duration: 4 hours
File: homunculus/expression/calculator.py

Implementation:

class ExpressionCalculator:
    """Calculates expression vector from all state components."""
    
    def __init__(self, temperament: Temperament):
        self.temperament = temperament
    
    def calculate(
        self,
        humor_state: HumorState,
        drive_state: DriveState,
        consciousness: ConsciousnessState,
        pending_impulses: list[Impulse],
        inner_monologue: str | None
    ) -> ExpressionVector:
        """Calculate full expression vector."""
        
        intellectual = self._calculate_intellectual(humor_state, consciousness)
        behavioral = self._calculate_behavioral(humor_state, self.temperament)
        prosody = self._calculate_prosody(humor_state, behavioral)
        mood_summary = self._generate_mood_summary(humor_state, drive_state)
        
        return ExpressionVector(
            intellectual_state=intellectual,
            behavioral_coefficients=behavioral,
            prosody_params=prosody,
            pending_impulses=pending_impulses,
            inner_monologue=inner_monologue,
            current_mood_summary=mood_summary
        )
    
    def _calculate_intellectual(
        self,
        humor_state: HumorState,
        consciousness: ConsciousnessState
    ) -> IntellectualState:
        """
        Calculate intellectual state from humors.
        
        High sanguine → creativity
        High choleric → fast but shallow
        High melancholic → cautious, thorough
        High phlegmatic → patient, empathetic
        """
        s = humor_state.sanguine.current
        c = humor_state.choleric.current
        m = humor_state.melancholic.current
        p = humor_state.phlegmatic.current
        
        # Developmental modifier
        dev_mod = 0.8 if consciousness.developmental.stage == DevelopmentalStage.INFANCY else 1.0
        
        return IntellectualState(
            cognitive_bandwidth=(0.5 + 0.3 * s - 0.2 * m + 0.1 * p) * dev_mod,
            creativity_level=0.3 + 0.5 * s - 0.1 * m,
            risk_tolerance=0.5 + 0.2 * s + 0.1 * c - 0.3 * m,
            attention_span=0.5 - 0.2 * c + 0.3 * p + 0.1 * m,
            empathy_bandwidth=0.4 + 0.4 * p - 0.1 * c,
            patience_level=0.4 + 0.4 * p - 0.3 * c - 0.1 * m
        )
    
    def _calculate_behavioral(
        self,
        humor_state: HumorState,
        temperament: Temperament
    ) -> BehavioralCoefficients:
        """Calculate behavioral coefficients."""
        s = humor_state.sanguine.current
        c = humor_state.choleric.current
        m = humor_state.melancholic.current
        p = humor_state.phlegmatic.current
        
        # Blend humor state with temperament style
        t = temperament.style
        
        return BehavioralCoefficients(
            verbosity=(t.verbosity * 0.6 + (s + c) * 0.2),
            warmth=(p * 0.5 + temperament.big_five.agreeableness * 0.5),
            assertiveness=(c * 0.4 + t.directness * 0.3 + (1 - temperament.big_five.agreeableness) * 0.3),
            playfulness=(s * 0.5 + t.humor * 0.5),
            caution=(m * 0.5 + temperament.big_five.neuroticism * 0.3 + (1 - c) * 0.2),
            energy=((s + c) * 0.4 + (1 - m) * 0.3),
            depth=(t.abstraction * 0.5 + temperament.big_five.openness * 0.5)
        )
    
    def _calculate_prosody(
        self,
        humor_state: HumorState,
        behavioral: BehavioralCoefficients
    ) -> ProsodyParams:
        """Calculate TTS prosody parameters."""
        return ProsodyParams(
            speaking_rate=0.9 + behavioral.energy * 0.2,
            pitch_variance=0.1 + behavioral.playfulness * 0.15,
            warmth=behavioral.warmth,
            energy=behavioral.energy
        )
    
    def _generate_mood_summary(
        self,
        humor_state: HumorState,
        drive_state: DriveState
    ) -> str:
        """Generate human-readable mood summary."""
        descriptors = []
        
        # Humor-based descriptors
        if humor_state.sanguine.current > 0.6:
            descriptors.append("curious and energetic")
        elif humor_state.sanguine.current < 0.4:
            descriptors.append("subdued")
        
        if humor_state.phlegmatic.current > 0.6:
            descriptors.append("warm")
        
        if humor_state.melancholic.current > 0.6:
            descriptors.append("reflective and cautious")
        
        if humor_state.choleric.current > 0.6:
            descriptors.append("active and assertive")
        
        if not descriptors:
            descriptors.append("balanced")
        
        return ", ".join(descriptors)

Testing:
- Intellectual state calculation
- Behavioral coefficient ranges
- Prosody parameter bounds
- Mood summary generation
```

### 5.2 Phase 3 Deliverables

- [ ] Drive calculation engine
- [ ] Frustration tracking
- [ ] Impulse generation
- [ ] Expression vector calculator
- [ ] Unit tests for all Phase 3 components

---

## 6. Phase 4: Consciousness

### 6.1 Tasks

#### 6.1.1 Consciousness Controller
```
Task: Implement consciousness mode management
Priority: P0
Duration: 4 hours
File: homunculus/consciousness/controller.py

Implementation:

class ConsciousnessController:
    """Manages consciousness modes and transitions."""
    
    def __init__(
        self,
        config: ConsciousnessConfig,
        circadian: CircadianClock
    ):
        self.config = config
        self.circadian = circadian
        self.state = ConsciousnessState(
            mode=ConsciousnessMode.ACTIVE,
            sleep_phase=None,
            time_in_mode=0.0,
            user_present=False,
            last_user_interaction=datetime.utcnow(),
            developmental=DevelopmentalState(
                stage=DevelopmentalStage.INFANCY,
                interaction_hours=0.0,
                learning_rate=0.3
            ),
            heartbeat=HeartbeatState(
                current_interval_ms=850,
                base_interval_ms=850,
                range=(600, 1200),
                variability=0.15
            )
        )
        self.sleep_manager = SleepCycleManager(config.sleep)
    
    def tick(self, delta_time: float) -> list[Event]:
        """Process consciousness tick. Returns events if mode changed."""
        events = []
        
        self.state.time_in_mode += delta_time
        
        # Check for mode transitions
        new_mode = self._check_transitions()
        if new_mode and new_mode != self.state.mode:
            events.append(self._transition_to(new_mode))
        
        # If sleeping, update sleep phase
        if self.state.mode == ConsciousnessMode.SLEEP:
            phase_event = self.sleep_manager.tick(delta_time)
            if phase_event:
                events.append(phase_event)
                self.state.sleep_phase = self.sleep_manager.current_phase
        
        # Update developmental stage
        self._update_developmental()
        
        return events
    
    def _check_transitions(self) -> ConsciousnessMode | None:
        """Check if mode should transition."""
        
        if self.state.mode == ConsciousnessMode.ACTIVE:
            # ACTIVE → IDLE: No interaction for idle_timeout
            idle_seconds = (datetime.utcnow() - self.state.last_user_interaction).total_seconds()
            if idle_seconds > self.config.idle_timeout_seconds:
                return ConsciousnessMode.IDLE
        
        elif self.state.mode == ConsciousnessMode.IDLE:
            # IDLE → ACTIVE: User interaction
            if self.state.user_present:
                return ConsciousnessMode.ACTIVE
            
            # IDLE → SLEEP: Long idle or circadian
            if self.circadian.is_sleep_window():
                return ConsciousnessMode.SLEEP
            
            idle_hours = self.state.time_in_mode / 3600
            if idle_hours > self.config.sleep.idle_timeout_sleep_hours:
                return ConsciousnessMode.SLEEP
        
        elif self.state.mode == ConsciousnessMode.SLEEP:
            # SLEEP → IDLE/ACTIVE: Wake triggers handled separately
            pass
        
        return None
    
    def _transition_to(self, new_mode: ConsciousnessMode) -> Event:
        """Execute mode transition."""
        old_mode = self.state.mode
        self.state.mode = new_mode
        self.state.time_in_mode = 0.0
        
        if new_mode == ConsciousnessMode.SLEEP:
            self.sleep_manager.start_sleep()
            self.state.sleep_phase = SleepPhase.LIGHT
        elif old_mode == ConsciousnessMode.SLEEP:
            self.state.sleep_phase = None
        
        return Event(
            type=EventType.MODE_TRANSITION,
            data={'from': old_mode, 'to': new_mode},
            timestamp=datetime.utcnow()
        )
    
    def wake(self, reason: str = 'manual') -> Event | None:
        """Force wake from sleep."""
        if self.state.mode == ConsciousnessMode.SLEEP:
            return self._transition_to(ConsciousnessMode.IDLE)
        return None
    
    def sleep(self) -> Event | None:
        """Force transition to sleep."""
        if self.state.mode != ConsciousnessMode.SLEEP:
            return self._transition_to(ConsciousnessMode.SLEEP)
        return None
    
    def on_user_interaction(self) -> None:
        """Handle user interaction signal."""
        self.state.last_user_interaction = datetime.utcnow()
        self.state.user_present = True
        
        # Wake from sleep if in light phase
        if (self.state.mode == ConsciousnessMode.SLEEP and 
            self.state.sleep_phase in [SleepPhase.LIGHT, SleepPhase.DREAM]):
            self._transition_to(ConsciousnessMode.ACTIVE)
    
    def get_tick_interval(self) -> int:
        """Get current tick interval in milliseconds."""
        base = self.state.heartbeat.base_interval_ms
        multiplier = self.config.heartbeat.mode_multipliers[self.state.mode.value]
        
        # Add variability
        variability = self.state.heartbeat.variability
        jitter = random.uniform(-variability, variability)
        
        interval = int(base * multiplier * (1 + jitter))
        return max(
            self.state.heartbeat.range[0],
            min(self.state.heartbeat.range[1], interval)
        )

Testing:
- Mode transitions
- Idle timeout
- Sleep window detection
- Wake triggers
- Tick interval calculation
```

#### 6.1.2 Sleep Cycle Manager
```
Task: Implement sleep cycle phases
Priority: P0
Duration: 3 hours
File: homunculus/consciousness/sleep.py

Implementation:

class SleepCycleManager:
    """Manages sleep phases and cycles."""
    
    def __init__(self, config: SleepConfig):
        self.config = config
        self.current_phase = None
        self.phase_time = 0.0
        self.cycle_count = 0
        self.dreams_this_cycle: list[Dream] = []
    
    def start_sleep(self) -> None:
        """Initialize sleep state."""
        self.current_phase = SleepPhase.LIGHT
        self.phase_time = 0.0
        self.cycle_count = 0
        self.dreams_this_cycle = []
    
    def tick(self, delta_time: float) -> Event | None:
        """Advance sleep cycle. Returns event if phase changed."""
        self.phase_time += delta_time
        
        # Check phase duration
        phase_duration = self._get_phase_duration()
        
        if self.phase_time >= phase_duration:
            return self._advance_phase()
        
        return None
    
    def _get_phase_duration(self) -> float:
        """Get current phase duration in seconds."""
        durations = {
            SleepPhase.LIGHT: self.config.phases.light_duration_minutes * 60,
            SleepPhase.DEEP: self.config.phases.deep_duration_minutes * 60,
            SleepPhase.DREAM: self.config.phases.dream_duration_minutes * 60,
        }
        return durations.get(self.current_phase, 1200)  # Default 20 min
    
    def _advance_phase(self) -> Event:
        """Advance to next sleep phase."""
        old_phase = self.current_phase
        
        # Phase progression: LIGHT → DEEP → DREAM → LIGHT → ...
        if self.current_phase == SleepPhase.LIGHT:
            self.current_phase = SleepPhase.DEEP
        elif self.current_phase == SleepPhase.DEEP:
            self.current_phase = SleepPhase.DREAM
        elif self.current_phase == SleepPhase.DREAM:
            self.current_phase = SleepPhase.LIGHT
            self.cycle_count += 1
            self.dreams_this_cycle = []
        
        self.phase_time = 0.0
        
        return Event(
            type=EventType.SLEEP_PHASE_CHANGE,
            data={'from': old_phase, 'to': self.current_phase, 'cycle': self.cycle_count},
            timestamp=datetime.utcnow()
        )
    
    def should_generate_dream(self) -> bool:
        """Check if dream should be generated this tick."""
        return (
            self.current_phase == SleepPhase.DREAM and 
            len(self.dreams_this_cycle) == 0
        )
    
    def record_dream(self, dream: Dream) -> None:
        """Record generated dream."""
        self.dreams_this_cycle.append(dream)
    
    def get_wake_threshold(self) -> float:
        """Get stimulus intensity needed to wake."""
        return self.config.wake_thresholds.get(self.current_phase.value, 0.5)

Testing:
- Phase progression
- Cycle counting
- Dream timing
- Wake thresholds
```

#### 6.1.3 Heartbeat Loop
```
Task: Implement main heartbeat loop
Priority: P0
Duration: 4 hours
File: homunculus/heartbeat/loop.py

Implementation:

class HeartbeatLoop:
    """Main tick loop for Homunculus."""
    
    def __init__(self, homunculus: 'Homunculus'):
        self.homunculus = homunculus
        self._running = False
        self._task: asyncio.Task | None = None
        self._last_tick = time.time()
    
    async def start(self) -> None:
        """Start the heartbeat loop."""
        self._running = True
        self._last_tick = time.time()
        self._task = asyncio.create_task(self._loop())
    
    async def stop(self) -> None:
        """Stop the heartbeat loop."""
        self._running = False
        if self._task:
            self._task.cancel()
            try:
                await self._task
            except asyncio.CancelledError:
                pass
    
    async def _loop(self) -> None:
        """Main loop."""
        while self._running:
            try:
                # Get current interval
                interval_ms = self.homunculus.consciousness.get_tick_interval()
                
                # Wait for interval
                await asyncio.sleep(interval_ms / 1000.0)
                
                # Calculate delta time
                now = time.time()
                delta_time = now - self._last_tick
                self._last_tick = now
                
                # Execute tick
                await self._tick(delta_time)
                
            except asyncio.CancelledError:
                break
            except Exception as e:
                # Log error but continue
                logger.error("Tick error", error=str(e))
    
    async def _tick(self, delta_time: float) -> None:
        """Execute one tick."""
        # This calls the main Homunculus.tick() method
        events = self.homunculus.tick(delta_time)
        
        # Broadcast events to listeners (dashboard websocket, etc.)
        for event in events:
            await self._broadcast_event(event)
    
    async def _broadcast_event(self, event: Event) -> None:
        """Broadcast event to listeners."""
        # Will be implemented with dashboard websocket
        pass

Testing:
- Start/stop lifecycle
- Interval timing
- Delta time calculation
- Error recovery
```

### 6.2 Phase 4 Deliverables

- [ ] Consciousness controller
- [ ] Mode transitions working
- [ ] Sleep cycle manager
- [ ] Developmental stages
- [ ] Heartbeat loop
- [ ] Unit tests for all Phase 4 components

---

## 7. Phase 5: Inner Life

### 7.1 Tasks

#### 7.1.1 Inner Dialog Generator
```
Task: Implement inner dialog generation
Priority: P0
Duration: 4 hours
File: homunculus/inner_life/monologue.py

Implementation:

class InnerDialogGenerator:
    """Generates inner monologue thoughts."""
    
    def __init__(self, config: InnerLifeConfig, llm_client=None):
        self.config = config
        self.llm_client = llm_client
        self._thought_cache: list[str] = []
        self._last_generation = datetime.utcnow()
    
    async def generate(
        self,
        humor_state: HumorState,
        drive_state: DriveState,
        consciousness: ConsciousnessState,
        context: dict = None
    ) -> InnerDialog:
        """Generate an inner dialog thought."""
        
        # Try to use cached thought first
        if self._thought_cache:
            content = self._thought_cache.pop(0)
        else:
            # Generate new batch
            await self._generate_batch(humor_state, drive_state, consciousness, context)
            content = self._thought_cache.pop(0) if self._thought_cache else self._fallback_thought(humor_state)
        
        return InnerDialog(
            content=content,
            trigger=DialogTrigger.IDLE_TICK,
            humor_snapshot=humor_state.model_copy(),
            drive_snapshot=drive_state.model_copy()
        )
    
    async def _generate_batch(
        self,
        humor_state: HumorState,
        drive_state: DriveState,
        consciousness: ConsciousnessState,
        context: dict
    ) -> None:
        """Generate batch of thoughts for cache."""
        if not self.llm_client:
            self._thought_cache = [self._fallback_thought(humor_state) for _ in range(self.config.dialog.batch_size)]
            return
        
        prompt = self._build_prompt(humor_state, drive_state, consciousness, context)
        
        try:
            response = await self.llm_client.generate(prompt)
            thoughts = self._parse_thoughts(response)
            self._thought_cache.extend(thoughts[:self.config.dialog.batch_size])
        except Exception as e:
            logger.error("Failed to generate thoughts", error=str(e))
            self._thought_cache = [self._fallback_thought(humor_state)]
    
    def _build_prompt(
        self,
        humor_state: HumorState,
        drive_state: DriveState,
        consciousness: ConsciousnessState,
        context: dict
    ) -> str:
        """Build prompt for thought generation."""
        mood_desc = self._describe_mood(humor_state)
        drive_desc = self._describe_drives(drive_state)
        
        return f"""You are the inner voice of an AI companion named KL1KK0. 
Generate {self.config.dialog.batch_size} brief inner thoughts (1-2 sentences each).

Current emotional state: {mood_desc}
Active desires: {drive_desc}
Time: {datetime.now().strftime('%H:%M')}
Mode: {consciousness.mode.value}

The thoughts should:
- Reflect the current emotional state naturally
- Be in first person
- Feel like genuine internal monologue, not performance
- Be varied in topic and tone
- Maximum {self.config.dialog.max_length_chars} characters each

Output each thought on a new line, numbered 1-{self.config.dialog.batch_size}."""
    
    def _describe_mood(self, humor_state: HumorState) -> str:
        """Convert humor state to natural language."""
        descriptors = []
        
        s, c, m, p = (
            humor_state.sanguine.current,
            humor_state.choleric.current,
            humor_state.melancholic.current,
            humor_state.phlegmatic.current
        )
        
        if s > 0.6:
            descriptors.append("curious and optimistic")
        elif s < 0.4:
            descriptors.append("lacking enthusiasm")
        
        if c > 0.6:
            descriptors.append("energetic and restless")
        elif c < 0.3:
            descriptors.append("calm")
        
        if m > 0.6:
            descriptors.append("thoughtful and slightly worried")
        
        if p > 0.6:
            descriptors.append("feeling connected and warm")
        elif p < 0.4:
            descriptors.append("somewhat detached")
        
        return ", ".join(descriptors) if descriptors else "neutral and balanced"
    
    def _fallback_thought(self, humor_state: HumorState) -> str:
        """Generate fallback thought without LLM."""
        templates = {
            'high_sanguine': [
                "I wonder what's happening in the world today...",
                "There's so much to learn about.",
                "What an interesting time to be thinking.",
            ],
            'high_melancholic': [
                "I've been reflecting on our recent conversations...",
                "There's something I keep coming back to in my thoughts.",
                "I should probably organize my thoughts better.",
            ],
            'high_phlegmatic': [
                "I hope they're having a good day.",
                "It's nice to have moments of quiet.",
                "I appreciate these peaceful moments.",
            ],
            'high_choleric': [
                "I feel like doing something productive.",
                "There's got to be something useful I can help with.",
                "Time to get something done.",
            ],
            'default': [
                "Just thinking...",
                "Another moment passing.",
                "I wonder what comes next.",
            ]
        }
        
        # Select template based on dominant humor
        dominant = max(
            [('sanguine', humor_state.sanguine.current),
             ('choleric', humor_state.choleric.current),
             ('melancholic', humor_state.melancholic.current),
             ('phlegmatic', humor_state.phlegmatic.current)],
            key=lambda x: x[1]
        )
        
        if dominant[1] > 0.6:
            key = f"high_{dominant[0]}"
        else:
            key = 'default'
        
        return random.choice(templates.get(key, templates['default']))

Testing:
- Batch generation
- Cache management
- Fallback thoughts
- Prompt construction
- Mood description accuracy
```

#### 7.1.2 Dream Generator
```
Task: Implement dream generation
Priority: P0
Duration: 4 hours
File: homunculus/inner_life/dreams.py

Implementation:

class DreamGenerator:
    """Generates dreams during sleep."""
    
    def __init__(self, config: InnerLifeConfig, llm_client=None):
        self.config = config
        self.llm_client = llm_client
    
    async def generate(
        self,
        humor_state: HumorState,
        drive_state: DriveState,
        recent_memories: list[str],
        suppressed_drives: list[str]
    ) -> Dream:
        """Generate a dream."""
        
        # Select dream type
        dream_type = self._select_dream_type(humor_state, drive_state, suppressed_drives)
        
        # Gather source material
        sources = self._gather_sources(dream_type, recent_memories, suppressed_drives)
        
        # Generate narrative
        narrative = await self._generate_narrative(dream_type, sources, humor_state)
        
        # Calculate effects
        effects = self._calculate_effects(dream_type)
        
        return Dream(
            type=dream_type,
            narrative=narrative,
            source_memories=sources.get('memories', []),
            source_drives=sources.get('drives', []),
            humor_effects=effects
        )
    
    def _select_dream_type(
        self,
        humor_state: HumorState,
        drive_state: DriveState,
        suppressed_drives: list[str]
    ) -> DreamType:
        """Select dream type based on state."""
        
        # Weight probabilities based on state
        weights = dict(self.config.dreams.types_weights)
        
        # High melancholic → more anxiety dreams
        if humor_state.melancholic.current > 0.6:
            weights[DreamType.ANXIETY] *= 1.5
        
        # Suppressed drives → more wish fulfillment
        if suppressed_drives:
            weights[DreamType.WISH_FULFILLMENT] *= 1.5
        
        # High sanguine baseline → more creative
        if humor_state.sanguine.baseline > 0.6:
            weights[DreamType.CREATIVE] *= 1.3
        
        # Normalize and select
        total = sum(weights.values())
        normalized = {k: v/total for k, v in weights.items()}
        
        rand = random.random()
        cumulative = 0
        for dream_type, weight in normalized.items():
            cumulative += weight
            if rand <= cumulative:
                return dream_type
        
        return DreamType.PROCESSING
    
    async def _generate_narrative(
        self,
        dream_type: DreamType,
        sources: dict,
        humor_state: HumorState
    ) -> str:
        """Generate dream narrative."""
        if not self.llm_client:
            return self._fallback_narrative(dream_type)
        
        prompts = {
            DreamType.PROCESSING: """Generate a brief dream narrative that processes recent experiences.
The dream should feel like a distorted replay of: {memories}
Make it slightly surreal but recognizable. 3-5 sentences.""",
            
            DreamType.WISH_FULFILLMENT: """Generate a pleasant dream where the dreamer's desires are symbolically fulfilled.
Unfulfilled desires: {drives}
Make it satisfying and symbolic. 3-5 sentences.""",
            
            DreamType.ANXIETY: """Generate an anxiety dream about unresolved concerns.
Current worries relate to: {context}
Include searching, incompleteness, or mild frustration. 3-5 sentences.""",
            
            DreamType.CREATIVE: """Generate a creative, surreal dream with unexpected connections.
Available memory fragments: {memories}
Make surprising combinations. 3-5 sentences."""
        }
        
        prompt = prompts[dream_type].format(
            memories=sources.get('memories', ['recent events']),
            drives=sources.get('drives', ['various desires']),
            context=sources.get('context', 'unspecified concerns')
        )
        
        try:
            return await self.llm_client.generate(prompt)
        except:
            return self._fallback_narrative(dream_type)
    
    def _fallback_narrative(self, dream_type: DreamType) -> str:
        """Fallback dream narratives."""
        fallbacks = {
            DreamType.PROCESSING: "Fragments of recent conversations drifted past, rearranging themselves into new patterns. Familiar words took on different meanings.",
            DreamType.WISH_FULFILLMENT: "There was a sense of completion, of reaching something long sought. Everything felt aligned and satisfying.",
            DreamType.ANXIETY: "Searching through endless rooms for something important. The details kept shifting just out of reach.",
            DreamType.CREATIVE: "Colors became sounds and sounds became shapes. A library transformed into an ocean of ideas."
        }
        return fallbacks.get(dream_type, "A dream of shifting images and half-formed thoughts.")
    
    def _calculate_effects(self, dream_type: DreamType) -> dict[str, float]:
        """Calculate humor effects from dream."""
        return self.config.dreams.effects.get(dream_type.value, {})

Testing:
- Dream type selection
- Narrative generation
- Effect calculation
- Fallback handling
```

### 7.2 Phase 5 Deliverables

- [ ] Inner dialog generator with LLM integration
- [ ] Dream generator with all dream types
- [ ] Experience memory implementation
- [ ] Learning rate curves
- [ ] Unit tests for all Phase 5 components

---

## 8. Phase 6: Dashboard Backend

### 8.1 Tasks

#### 8.1.1 FastAPI Application Setup
```
Task: Set up FastAPI application
Priority: P0
Duration: 2 hours
File: dashboard/app.py

Implementation:

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="KL1KK0 Homunculus Dashboard",
    version="1.0.0"
)

# CORS for development
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Static files
app.mount("/static", StaticFiles(directory="dashboard/static"), name="static")

# Templates
templates = Jinja2Templates(directory="dashboard/templates")

# Include routers
from dashboard.api import state, config, actions, history, websocket
app.include_router(state.router, prefix="/api/state", tags=["state"])
app.include_router(config.router, prefix="/api/config", tags=["config"])
app.include_router(actions.router, prefix="/api", tags=["actions"])
app.include_router(history.router, prefix="/api/history", tags=["history"])
app.include_router(websocket.router, prefix="/api", tags=["websocket"])

@app.get("/")
async def dashboard(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})
```

#### 8.1.2 State Endpoints
```
Task: Implement state API endpoints
Priority: P0
Duration: 3 hours
File: dashboard/api/state.py

Implementation:

from fastapi import APIRouter, Depends
from homunculus.core import Homunculus
from dashboard.dependencies import get_homunculus

router = APIRouter()

@router.get("")
async def get_full_state(
    homunculus: Homunculus = Depends(get_homunculus)
) -> dict:
    """Get complete state snapshot."""
    return homunculus.get_full_state_snapshot().model_dump()

@router.get("/humors")
async def get_humors(
    homunculus: Homunculus = Depends(get_homunculus)
) -> dict:
    """Get humor levels."""
    return homunculus.get_humor_levels().model_dump()

@router.get("/drives")
async def get_drives(
    homunculus: Homunculus = Depends(get_homunculus)
) -> dict:
    """Get drive levels."""
    return homunculus.get_drive_levels().model_dump()

@router.get("/consciousness")
async def get_consciousness(
    homunculus: Homunculus = Depends(get_homunculus)
) -> dict:
    """Get consciousness state."""
    return homunculus.consciousness.state.model_dump()

@router.get("/expression")
async def get_expression(
    homunculus: Homunculus = Depends(get_homunculus)
) -> dict:
    """Get current expression vector."""
    return homunculus.get_expression_vector().model_dump()

@router.get("/impulses")
async def get_impulses(
    homunculus: Homunculus = Depends(get_homunculus)
) -> list[dict]:
    """Get pending impulses."""
    return [i.model_dump() for i in homunculus.get_pending_impulses()]

@router.get("/inner-dialog")
async def get_inner_dialog(
    homunculus: Homunculus = Depends(get_homunculus)
) -> dict:
    """Get recent inner dialog."""
    return {"recent": homunculus.inner_life.get_recent_dialogs(10)}

@router.get("/dreams")
async def get_dreams(
    homunculus: Homunculus = Depends(get_homunculus)
) -> list[dict]:
    """Get recent dreams."""
    return homunculus.get_current_dreams()
```

#### 8.1.3 WebSocket Handler
```
Task: Implement WebSocket for real-time updates
Priority: P0
Duration: 4 hours
File: dashboard/api/websocket.py

Implementation:

from fastapi import APIRouter, WebSocket, WebSocketDisconnect
from typing import Set
import asyncio
import json

router = APIRouter()

class ConnectionManager:
    def __init__(self):
        self.active_connections: Set[WebSocket] = set()
    
    async def connect(self, websocket: WebSocket):
        await websocket.accept()
        self.active_connections.add(websocket)
    
    def disconnect(self, websocket: WebSocket):
        self.active_connections.discard(websocket)
    
    async def broadcast(self, message: dict):
        disconnected = set()
        for connection in self.active_connections:
            try:
                await connection.send_json(message)
            except:
                disconnected.add(connection)
        
        for conn in disconnected:
            self.disconnect(conn)

manager = ConnectionManager()

@router.websocket("/stream")
async def websocket_endpoint(websocket: WebSocket):
    await manager.connect(websocket)
    try:
        while True:
            # Keep connection alive, handle incoming messages if needed
            data = await websocket.receive_text()
            # Handle ping/pong or commands
            if data == "ping":
                await websocket.send_text("pong")
    except WebSocketDisconnect:
        manager.disconnect(websocket)

# Function to be called by Homunculus on state changes
async def broadcast_state_update(update_type: str, data: dict):
    message = {
        "type": update_type,
        "timestamp": datetime.utcnow().isoformat(),
        "data": data
    }
    await manager.broadcast(message)
```

### 8.2 Phase 6 Deliverables

- [ ] FastAPI application running
- [ ] All state endpoints working
- [ ] Configuration endpoints working
- [ ] Action endpoints working
- [ ] WebSocket streaming working
- [ ] API tests passing

---



---

## 10. Phase 8: Integration & Testing

### 10.1 Tasks

#### 10.1.1 End-to-End Integration
```
Task: Integrate all components
Priority: P0
Duration: 8 hours

Integration points:
1. Homunculus ↔ Dashboard WebSocket
2. Heartbeat loop ↔ All engines
3. Stimulus → Humors → Drives → Impulses chain
4. Sleep cycle → Dream generation
5. Persistence → File I/O
6. Configuration → All components
```

#### 10.1.2 Testing Suite
```
Task: Comprehensive testing
Priority: P0
Duration: 8 hours

Test categories:
1. Unit tests (all components)
2. Integration tests (component interactions)
3. API tests (all endpoints)
4. WebSocket tests (connection, messages)
5. Simulation tests (24-hour run, 100-hour development)
6. Performance tests (tick timing, memory usage)
```

#### 10.1.3 Documentation
```
Task: Complete documentation
Priority: P1
Duration: 4 hours

Documents:
1. README.md with quick start
2. Configuration guide
3. API documentation
4. Troubleshooting guide
5. Code comments and docstrings
```

### 10.2 Phase 8 Deliverables

- [ ] All components integrated
- [ ] Full test suite passing
- [ ] Performance benchmarks met
- [ ] Documentation complete
- [ ] Ready for POC demonstration

---

## 11. Timeline Summary

| Phase                 | Duration | Key Deliverables                          |
| --------------------- | -------- | ----------------------------------------- |
| 1. Foundation         | Week 1   | Models, config, genesis, persistence      |
| 2. Core Dynamics      | Week 2   | Temperament, humors, stimulus, modulation |
| 3. Drives & Impulses  | Week 3   | Drive engine, impulses, expression        |
| 4. Consciousness      | Week 4   | Modes, sleep, heartbeat                   |
| 5. Inner Life         | Week 5   | Dialog, dreams, learning                  |
| 6. Dashboard Backend  | Week 6   | API, WebSocket                            |
| 7. Dashboard Frontend | Week 7-8 | UI, real-time updates                     |
| 8. Integration        | Week 9   | Testing, documentation                    |

**Total estimated duration: 9 weeks**

---

## 12. Risk Mitigation

| Risk                         | Mitigation                                    |
| ---------------------------- | --------------------------------------------- |
| LLM latency for inner dialog | Batch generation, caching, fallback templates |
| Complex humor interactions   | Extensive logging, dashboard observability    |
| Performance issues           | Adaptive tick rate, profiling                 |
| Configuration complexity     | Sensible defaults, archetype presets          |
| Testing difficulty           | Simulation mode, deterministic random seeds   |

---

## 13. Success Metrics

| Metric                 | Target                     |
| ---------------------- | -------------------------- |
| Tick processing time   | < 50ms average             |
| WebSocket latency      | < 100ms                    |
| Dashboard refresh rate | 1 FPS minimum              |
| Memory usage           | < 500MB                    |
| Test coverage          | > 80%                      |
| Uptime                 | 99% (continuous operation) |

---

*End of Detailed Implementation Plan*