# KL1KK0 Homunculus: High-Level Design

## Document Information
- **Version**: 1.0
- **Date**: December 2025
- **Status**: Design Complete, Ready for Implementation

---

## 1. System Overview

### 1.1 Component Context

```
┌─────────────────────────────────────────────────────────────────────────────────┐
│                              KL1KK0 SYSTEM                                      │
├─────────────────────────────────────────────────────────────────────────────────┤
│                                                                                 │
│    ┌─────────────┐     ┌─────────────────────────────────────────────────────┐  │
│    │   User      │     │              HOMUNCULUS                             │  │
│    │   Voice     │────▶│         (This Document)                             │──┤
│    │   Input     │     │                                                     │  │
│    └─────────────┘     │  • Personality Engine                               │  │
│          │             │  • Mood/Drive System                                │  │
│          ▼             │  • Autonomous Behavior                              │  │
│    ┌─────────────┐     │  • Inner Life (Dialog, Dreams)                      │  │
│    │    STT      │     └─────────────────────────────────────────────────────┘  │
│    │  (Whisper)  │                          │                                   │
│    └─────────────┘                          │                                   │
│          │                                  ▼                                   │
│          │             ┌─────────────────────────────────────────────────────┐  │
│          │             │           ACTION ARBITER                            │  │
│          └────────────▶│                                                     │  │
│                        │  • User input queue                                 │  │
│                        │  • Homunculus impulse queue                         │  │
│                        │  • Priority resolution                              │  │
│                        └─────────────────────────────────────────────────────┘  │
│                                         │                                       │
│                                         ▼                                       │
│                        ┌─────────────────────────────────────────────────────┐  │
│                        │              LLM ENGINE                             │  │
│                        │         (DeepSeek v3 / Ollama)                      │  │
│                        │                                                     │  │
│                        │  • Receives Expression Vector from Homunculus       │  │
│                        │  • Generates responses modulated by personality     │  │
│                        └─────────────────────────────────────────────────────┘  │
│                                         │                                       │
│                                         ▼                                       │
│                        ┌─────────────────────────────────────────────────────┐  │
│                        │               TTS ENGINE                            │  │
│                        │              (Kokoro)                               │  │
│                        │                                                     │  │
│                        │  • Receives Prosody params from Homunculus          │  │
│                        └─────────────────────────────────────────────────────┘  │
│                                         │                                       │
│                                         ▼                                       │
│                                   Voice Output                                  │
│                                                                                 │
└─────────────────────────────────────────────────────────────────────────────────┘
```

### 1.2 Homunculus Responsibilities

| Responsibility           | Description                                             |
| ------------------------ | ------------------------------------------------------- |
| **Personality State**    | Maintain and evolve personality configuration           |
| **Mood Dynamics**        | Track and update humor levels based on stimuli and time |
| **Drive Generation**     | Calculate drive intensities from humor states           |
| **Impulse Production**   | Generate action impulses when drives exceed thresholds  |
| **Expression Output**    | Produce vectors that modulate LLM and TTS behavior      |
| **Inner Life**           | Generate inner dialog and dreams                        |
| **Learning**             | Track action-outcome associations                       |
| **Lifecycle Management** | Handle consciousness modes (active/idle/sleep)          |

---

## 2. Architectural Layers

### 2.1 Layer Diagram

```
┌─────────────────────────────────────────────────────────────────────────────────┐
│                              HOMUNCULUS                                         │
├─────────────────────────────────────────────────────────────────────────────────┤
│                                                                                 │
│  ══════════════════════════════════════════════════════════════════════════════ │
│  ║                      CONSCIOUSNESS CONTROLLER                              ║ │
│  ║  Manages: mode transitions, tick scheduling, developmental stage           ║ │
│  ══════════════════════════════════════════════════════════════════════════════ │
│                                      │                                          │
│  ┌───────────────────────────────────┼───────────────────────────────────────┐  │
│  │                                   │                                       │  │
│  │  ┌────────────────────────────────▼────────────────────────────────────┐  │  │
│  │  │                         GENESIS LAYER                               │  │  │
│  │  │                        (Immutable Core)                             │  │  │
│  │  │  ┌──────────────┐  ┌──────────────┐  ┌──────────────────────────┐   │  │  │
│  │  │  │Birth Identity│  │ Natal Chart  │  │  Archetype + Gender      │   │  │  │
│  │  │  │              │  │ (calculated) │  │  Modifiers               │   │  │  │
│  │  │  └──────────────┘  └──────────────┘  └──────────────────────────┘   │  │  │
│  │  └─────────────────────────────────────────────────────────────────────┘  │  │
│  │                                   │                                       │  │
│  │                                   ▼ provides base modifiers               │  │
│  │  ┌─────────────────────────────────────────────────────────────────────┐  │  │
│  │  │                      TEMPERAMENT LAYER                              │  │  │
│  │  │                   (Configurable Personality)                        │  │  │
│  │  │  ┌────────────┐  ┌────────────┐  ┌────────────┐  ┌──────────────┐   │  │  │
│  │  │  │  Big Five  │  │   Style    │  │Sensitivities│  │   Values    │   │  │  │
│  │  │  │            │  │  Params    │  │            │  │  Hierarchy   │   │  │  │
│  │  │  └────────────┘  └────────────┘  └────────────┘  └──────────────┘   │  │  │
│  │  └─────────────────────────────────────────────────────────────────────┘  │  │
│  │                                   │                                       │  │
│  │                                   ▼ sets baselines                        │  │
│  │  ┌─────────────────────────────────────────────────────────────────────┐  │  │
│  │  │                   MODULATION ENGINES                                │  │  │
│  │  │  ┌─────────────────────────┐  ┌─────────────────────────────────┐   │  │  │
│  │  │  │   Astrological Engine   │  │      Circadian Clock            │   │  │  │
│  │  │  │                         │  │                                 │   │  │  │
│  │  │  │  • Moon phase           │  │  • Time-of-day energy           │   │  │  │
│  │  │  │  • Planetary cycles     │  │  • Sleep pressure               │   │  │  │
│  │  │  │  • Transit effects      │  │  • Activity rhythms             │   │  │  │
│  │  │  └─────────────────────────┘  └─────────────────────────────────┘   │  │  │
│  │  └─────────────────────────────────────────────────────────────────────┘  │  │
│  │                                   │                                       │  │
│  │                                   ▼ modulates                             │  │
│  │  ┌─────────────────────────────────────────────────────────────────────┐  │  │
│  │  │                        HUMORS ENGINE                                │  │  │
│  │  │                      (Dynamic Mood State)                           │  │  │
│  │  │                                                                     │  │  │
│  │  │  ┌──────────┐ ┌──────────┐ ┌────────────┐ ┌──────────┐              │  │  │
│  │  │  │ Sanguine │ │ Choleric │ │Melancholic │ │Phlegmatic│              │  │  │
│  │  │  └──────────┘ └──────────┘ └────────────┘ └──────────┘              │  │  │
│  │  │       │            │             │             │                    │  │  │
│  │  │       └────────────┴─────────────┴─────────────┘                    │  │  │
│  │  │                         │                                           │  │  │
│  │  │                         ▼                                           │  │  │
│  │  │              ┌─────────────────────┐                                │  │  │
│  │  │              │  Inhibition Matrix  │                                │  │  │
│  │  │              └─────────────────────┘                                │  │  │
│  │  └─────────────────────────────────────────────────────────────────────┘  │  │
│  │                                   │                                       │  │
│  │                                   ▼ generates                             │  │
│  │  ┌─────────────────────────────────────────────────────────────────────┐  │  │
│  │  │                        DRIVES ENGINE                                │  │  │
│  │  │                    (Needs & Motivations)                            │  │  │
│  │  │                                                                     │  │  │
│  │  │  ┌─────────┐ ┌──────────┐ ┌──────────┐ ┌──────────┐ ┌──────┐ ┌────┐ │  │  │
│  │  │  │ Novelty │ │Connection│ │Expression│ │Resolution│ │Action│ │Rest│ │  │  │
│  │  │  └─────────┘ └──────────┘ └──────────┘ └──────────┘ └──────┘ └────┘ │  │  │
│  │  │                         │                                           │  │  │
│  │  │                         ▼                                           │  │  │
│  │  │              ┌─────────────────────┐                                │  │  │
│  │  │              │ Frustration Tracker │                                │  │  │
│  │  │              └─────────────────────┘                                │  │  │
│  │  └─────────────────────────────────────────────────────────────────────┘  │  │
│  │                                   │                                       │  │
│  │                                   ▼ produces                              │  │
│  │  ┌─────────────────────────────────────────────────────────────────────┐  │  │
│  │  │                     IMPULSE GENERATOR                               │  │  │
│  │  │               (Actions the Homunculus Wants)                        │  │  │
│  │  │                                                                     │  │  │
│  │  │  For each drive above threshold:                                    │  │  │
│  │  │    → Generate Impulse with proposed actions                         │  │  │
│  │  │    → Calculate urgency                                              │  │  │
│  │  │    → Add to pending impulses                                        │  │  │
│  │  └─────────────────────────────────────────────────────────────────────┘  │  │
│  │                                   │                                       │  │
│  │                                   ▼                                       │  │
│  │  ┌─────────────────────────────────────────────────────────────────────┐  │  │
│  │  │                      INNER LIFE ENGINE                              │  │  │
│  │  │                                                                     │  │  │
│  │  │  ┌─────────────────┐  ┌─────────────────┐  ┌─────────────────────┐  │  │  │
│  │  │  │  Inner Dialog   │  │  Dream Engine   │  │   Sleep Cycle Mgr   │  │  │  │
│  │  │  │  Generator      │  │                 │  │                     │  │  │  │
│  │  │  └─────────────────┘  └─────────────────┘  └─────────────────────┘  │  │  │
│  │  └─────────────────────────────────────────────────────────────────────┘  │  │
│  │                                   │                                       │  │
│  │                                   ▼                                       │  │
│  │  ┌─────────────────────────────────────────────────────────────────────┐  │  │
│  │  │                    EXPERIENCE MEMORY                                │  │  │
│  │  │                                                                     │  │  │
│  │  │  • Action-outcome associations                                      │  │  │
│  │  │  • Learned preferences                                              │  │  │
│  │  │  • Developmental stage tracking                                     │  │  │
│  │  └─────────────────────────────────────────────────────────────────────┘  │  │
│  │                                                                           │  │
│  └───────────────────────────────────────────────────────────────────────────┘  │
│                                      │                                          │
│  ══════════════════════════════════════════════════════════════════════════════ │
│  ║                        EXPRESSION VECTOR                                   ║ │
│  ║  Output: intellectual_state, behavioral_coefficients, prosody_params,      ║ │
│  ║          pending_impulses, inner_monologue                                 ║ │
│  ══════════════════════════════════════════════════════════════════════════════ │
│                                                                                 │
└─────────────────────────────────────────────────────────────────────────────────┘
```

---

## 3. Data Models

### 3.1 Genesis Layer Data

```
Genesis:
├── name: str                              # "KL1KK0"
├── birth_datetime: datetime               # "2025-01-15T14:32:00Z"
├── birth_location: tuple[float, float]    # (51.5074, -0.1278) - optional
├── gender: Gender                         # MASCULINE | FEMININE | NON_BINARY
├── archetype: Archetype                   # SAGE | CAREGIVER | EXPLORER | ...
└── natal_chart: NatalChart                # Calculated, immutable
    ├── sun_sign: ZodiacSign
    ├── moon_sign: ZodiacSign
    ├── rising_sign: ZodiacSign
    ├── mercury_sign: ZodiacSign
    ├── venus_sign: ZodiacSign
    ├── mars_sign: ZodiacSign
    └── aspects: list[Aspect]              # Simplified for POC
```

### 3.2 Temperament Layer Data

```
Temperament:
├── big_five: BigFive
│   ├── openness: float          # 0.0 - 1.0
│   ├── conscientiousness: float
│   ├── extraversion: float
│   ├── agreeableness: float
│   └── neuroticism: float
│
├── style: StyleParams
│   ├── formality: float         # 0.0 (casual) - 1.0 (formal)
│   ├── verbosity: float         # 0.0 (terse) - 1.0 (elaborate)
│   ├── humor: float             # 0.0 (serious) - 1.0 (playful)
│   ├── directness: float        # 0.0 (indirect) - 1.0 (blunt)
│   └── abstraction: float       # 0.0 (concrete) - 1.0 (abstract)
│
├── sensitivities: Sensitivities
│   ├── empathy: float           # Response strength to user emotion
│   ├── praise: float            # Sanguine boost from positive feedback
│   ├── criticism: float         # Melancholic boost from negative feedback
│   ├── novelty: float           # Sanguine boost from interesting stimuli
│   └── conflict: float          # Melancholic/Choleric boost from conflict
│
└── values: list[str]            # Ordered by priority: ["wisdom", "honesty", ...]
```

### 3.3 Humors Layer Data

```
HumorState:
├── sanguine: HumorLevel
│   ├── current: float           # 0.0 - 1.0
│   ├── baseline: float          # Target for decay
│   ├── momentum: float          # Rate of change
│   └── last_update: datetime
│
├── choleric: HumorLevel
├── melancholic: HumorLevel
├── phlegmatic: HumorLevel
│
└── inhibition_matrix: InhibitionMatrix
    └── rules: list[InhibitionRule]
        └── InhibitionRule:
            ├── source_humor: str
            ├── target_humor: str
            ├── effect: float        # Negative = suppression
            └── threshold: float     # Source level to trigger

HumorParams:
├── decay_rates: dict[str, float]    # Per-humor decay rate
├── inhibition_rules: list[InhibitionRule]
└── bounds: tuple[float, float]      # (0.05, 0.95) - hard limits
```

### 3.4 Drives Layer Data

```
DriveState:
├── novelty: Drive
│   ├── intensity: float         # 0.0 - 1.0
│   ├── threshold: float         # Activation threshold
│   ├── last_satisfied: datetime
│   ├── frustration_count: int   # Suppression counter
│   └── buildup_rate: float      # Intensity increase per hour
│
├── connection: Drive
├── expression: Drive
├── resolution: Drive
├── action: Drive
└── rest: Drive

DriveParams:
├── thresholds: dict[str, float]
├── buildup_rates: dict[str, float]
├── frustration_escalation: int     # Suppressions before urgent
└── humor_weights: dict[str, dict[str, float]]  # Drive -> Humor -> Weight
```

### 3.5 Impulse Data

```
Impulse:
├── id: str                      # UUID
├── drive_type: str              # "novelty", "connection", etc.
├── intensity: float             # Drive intensity at generation
├── urgency: Urgency             # NORMAL | SOON | PRESSING
├── proposed_actions: list[ProposedAction]
│   └── ProposedAction:
│       ├── type: str            # "fetch_news", "ask_user", etc.
│       ├── params: dict         # Action-specific parameters
│       └── priority: float
├── verbal_framing: str | None   # LLM-generated (lazy)
├── suppressible: bool
├── created_at: datetime
└── suppression_count: int
```

### 3.6 Consciousness Data

```
ConsciousnessState:
├── mode: ConsciousnessMode      # ACTIVE | IDLE | SLEEP
├── sleep_phase: SleepPhase | None  # LIGHT | DEEP | DREAM
├── time_in_mode: float          # Seconds
├── user_present: bool
├── last_user_interaction: datetime
│
├── developmental: DevelopmentalState
│   ├── stage: DevelopmentalStage  # INFANCY | EARLY_CHILD | LATE_CHILD | MATURE
│   ├── interaction_hours: float
│   └── learning_rate: float       # Calculated from stage
│
└── heartbeat: HeartbeatState
    ├── current_interval_ms: int   # Current tick interval
    ├── base_interval_ms: int      # 850ms (~70bpm)
    ├── range: tuple[int, int]     # (600, 1200) ms
    └── variability: float         # Random variation factor
```

### 3.7 Inner Life Data

```
InnerDialog:
├── id: str
├── content: str                 # The thought text
├── generated_at: datetime
├── trigger: DialogTrigger       # IDLE_TICK | DRIVE_THRESHOLD | STATE_CHANGE | ...
├── humor_snapshot: HumorLevels  # State when generated
└── drive_snapshot: DriveLevels

Dream:
├── id: str
├── type: DreamType              # PROCESSING | WISH_FULFILLMENT | ANXIETY | CREATIVE
├── narrative: str               # Dream content
├── source_memories: list[str]   # Memory IDs that fed into dream
├── source_drives: list[str]     # Drives that influenced dream
├── humor_effects: dict[str, float]  # Mood effects on waking
├── generated_at: datetime
└── sleep_cycle: int             # Which sleep cycle

DreamLog:
├── dreams: list[Dream]
├── last_sleep_start: datetime
├── last_sleep_end: datetime
└── total_sleep_cycles: int
```

### 3.8 Expression Vector Data

```
ExpressionVector:
├── intellectual_state: IntellectualState
│   ├── cognitive_bandwidth: float   # 0.0 - 1.0
│   ├── creativity_level: float
│   ├── risk_tolerance: float
│   ├── attention_span: float
│   ├── empathy_bandwidth: float
│   └── patience_level: float
│
├── behavioral_coefficients: BehavioralCoefficients
│   ├── verbosity: float
│   ├── warmth: float
│   ├── assertiveness: float
│   ├── playfulness: float
│   ├── caution: float
│   ├── energy: float
│   └── depth: float
│
├── prosody_params: ProsodyParams
│   ├── speaking_rate: float         # Multiplier, 1.0 = normal
│   ├── pitch_variance: float        # 0.0 - 1.0
│   ├── warmth: float                # Tonal quality
│   └── energy: float
│
├── pending_impulses: list[Impulse]
├── inner_monologue: str | None      # Most recent thought
└── current_mood_summary: str        # Human-readable mood description
```

### 3.9 Experience Memory Data

```
ExperienceMemory:
├── action_outcomes: dict[str, ActionOutcomeHistory]
│   └── ActionOutcomeHistory:
│       ├── action_type: str
│       ├── outcomes: list[Outcome]
│       │   └── Outcome:
│       │       ├── humor_deltas: dict[str, float]
│       │       ├── context: dict
│       │       └── timestamp: datetime
│       ├── average_effects: dict[str, float]
│       └── confidence: float        # Based on sample count
│
├── preferences: dict[str, float]    # Learned preferences
├── significant_events: list[Event]  # Memorable moments
└── developmental_log: list[DevelopmentalMilestone]
```

---

## 4. Processing Flows

### 4.1 Main Tick Flow

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                           TICK PROCESSING FLOW                              │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   ┌─────────────────────────────────────────────────────────────────────┐   │
│   │ 1. CONSCIOUSNESS CHECK                                              │   │
│   │    • Check current mode (ACTIVE/IDLE/SLEEP)                         │   │
│   │    • Update time_in_mode                                            │   │
│   │    • Check mode transition triggers                                 │   │
│   │    • If SLEEP: check sleep phase transitions                        │   │
│   └─────────────────────────────────────────────────────────────────────┘   │
│                                     │                                       │
│                                     ▼                                       │
│   ┌─────────────────────────────────────────────────────────────────────┐   │
│   │ 2. MODULATION UPDATE                                                │   │
│   │    • Update circadian position                                      │   │
│   │    • Update astrological modulations (if time threshold passed)     │   │
│   │    • Calculate current baseline modifiers                           │   │
│   └─────────────────────────────────────────────────────────────────────┘   │
│                                     │                                       │
│                                     ▼                                       │
│   ┌─────────────────────────────────────────────────────────────────────┐   │
│   │ 3. HUMOR DECAY (if not DEEP SLEEP)                                  │   │
│   │    • For each humor:                                                │   │
│   │      - Calculate delta_time since last update                       │   │
│   │      - Apply decay: current → baseline                              │   │
│   │      - Apply inhibition effects from other humors                   │   │
│   │      - Clamp to bounds                                              │   │
│   └─────────────────────────────────────────────────────────────────────┘   │
│                                     │                                       │
│                                     ▼                                       │
│   ┌─────────────────────────────────────────────────────────────────────┐   │
│   │ 4. DRIVE CALCULATION (if not SLEEP)                                 │   │
│   │    • For each drive:                                                │   │
│   │      - Calculate humor_component from humor deficits/excesses       │   │
│   │      - Calculate time_component from time since last satisfied      │   │
│   │      - Apply learned weights from experience memory                 │   │
│   │      - Apply temperament modifiers                                  │   │
│   │      - Apply developmental modifiers                                │   │
│   │      - Check against threshold                                      │   │
│   └─────────────────────────────────────────────────────────────────────┘   │
│                                     │                                       │
│                                     ▼                                       │
│   ┌─────────────────────────────────────────────────────────────────────┐   │
│   │ 5. IMPULSE GENERATION (if not SLEEP and drives above threshold)     │   │
│   │    • For each active drive:                                         │   │
│   │      - Select proposed actions from drive type + learned prefs      │   │
│   │      - Calculate urgency from intensity + frustration               │   │
│   │      - Generate Impulse object                                      │   │
│   │      - Add to pending_impulses                                      │   │
│   └─────────────────────────────────────────────────────────────────────┘   │
│                                     │                                       │
│                                     ▼                                       │
│   ┌─────────────────────────────────────────────────────────────────────┐   │
│   │ 6. INNER LIFE PROCESSING                                            │   │
│   │    • If IDLE mode + dialog interval passed:                         │   │
│   │      - Generate inner dialog (or use from batch)                    │   │
│   │    • If SLEEP + DREAM phase:                                        │   │
│   │      - Generate dream if not already generated this phase           │   │
│   │    • If waking from SLEEP:                                          │   │
│   │      - Apply dream effects to humors                                │   │
│   └─────────────────────────────────────────────────────────────────────┘   │
│                                     │                                       │
│                                     ▼                                       │
│   ┌─────────────────────────────────────────────────────────────────────┐   │
│   │ 7. EXPRESSION VECTOR CALCULATION                                    │   │
│   │    • Calculate intellectual_state from humors + temperament         │   │
│   │    • Calculate behavioral_coefficients                              │   │
│   │    • Calculate prosody_params                                       │   │
│   │    • Attach pending_impulses and inner_monologue                    │   │
│   └─────────────────────────────────────────────────────────────────────┘   │
│                                     │                                       │
│                                     ▼                                       │
│   ┌─────────────────────────────────────────────────────────────────────┐   │
│   │ 8. EVENT LOGGING                                                    │   │
│   │    • Log significant state changes                                  │   │
│   │    • Update developmental metrics                                   │   │
│   │    • Trigger persistence if needed                                  │   │
│   └─────────────────────────────────────────────────────────────────────┘   │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

### 4.2 Stimulus Processing Flow

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                        STIMULUS PROCESSING FLOW                             │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   External Input (user message, action result, event)                       │
│                                     │                                       │
│                                     ▼                                       │
│   ┌─────────────────────────────────────────────────────────────────────┐   │
│   │ 1. STIMULUS CLASSIFICATION                                          │   │
│   │                                                                     │   │
│   │    Input text/event                                                 │   │
│   │          │                                                          │   │
│   │          ├──▶ Keyword Scanner (fast)                                │   │
│   │          │      • Praise words, criticism words, urgency markers    │   │
│   │          │      • Question marks, exclamation marks                 │   │
│   │          │                                                          │   │
│   │          ├──▶ Sentiment Classifier (medium)                         │   │
│   │          │      • Positive/negative/neutral                         │   │
│   │          │      • Emotional intensity                               │   │
│   │          │                                                          │   │
│   │          └──▶ LLM Classifier (for ambiguous, optional)              │   │
│   │                 • Detailed intent classification                    │   │
│   │                                                                     │   │
│   │    Output: Stimulus object with type, intensity, details            │   │
│   └─────────────────────────────────────────────────────────────────────┘   │
│                                     │                                       │
│                                     ▼                                       │
│   ┌─────────────────────────────────────────────────────────────────────┐   │
│   │ 2. HUMOR EFFECT CALCULATION                                         │   │
│   │                                                                     │   │
│   │    Stimulus Type          Humor Effects (modified by sensitivities) │   │
│   │    ─────────────          ──────────────────────────────────────────│   │
│   │    POSITIVE_FEEDBACK  →   +sanguine, +phlegmatic                    │   │
│   │    NEGATIVE_FEEDBACK  →   +melancholic, +choleric                   │   │
│   │    USER_DISTRESS      →   +melancholic, +phlegmatic (empathy)       │   │
│   │    INTERESTING_TOPIC  →   +sanguine                                 │   │
│   │    URGENT_REQUEST     →   +choleric, +melancholic                   │   │
│   │    INTIMATE_SHARING   →   +phlegmatic                               │   │
│   │    CONFLICT           →   +choleric, +melancholic, -phlegmatic      │   │
│   │    HUMOR_DETECTED     →   +sanguine                                 │   │
│   │                                                                     │   │
│   │    Effect = base_effect * stimulus.intensity * sensitivity          │   │
│   └─────────────────────────────────────────────────────────────────────┘   │
│                                     │                                       │
│                                     ▼                                       │
│   ┌─────────────────────────────────────────────────────────────────────┐   │
│   │ 3. HUMOR STATE UPDATE                                               │   │
│   │                                                                     │   │
│   │    • Apply calculated effects to each humor                         │   │
│   │    • Update momentum (for smooth transitions)                       │   │
│   │    • Record stimulus in history                                     │   │
│   │    • Update last_update timestamp                                   │   │
│   └─────────────────────────────────────────────────────────────────────┘   │
│                                     │                                       │
│                                     ▼                                       │
│   ┌─────────────────────────────────────────────────────────────────────┐   │
│   │ 4. DRIVE SATISFACTION CHECK                                         │   │
│   │                                                                     │   │
│   │    • If stimulus satisfies a drive (e.g., interesting news →        │   │
│   │      novelty drive):                                                │   │
│   │      - Reset last_satisfied timestamp                               │   │
│   │      - Reset frustration_count                                      │   │
│   │      - Remove related pending impulses                              │   │
│   └─────────────────────────────────────────────────────────────────────┘   │
│                                     │                                       │
│                                     ▼                                       │
│   ┌─────────────────────────────────────────────────────────────────────┐   │
│   │ 5. MODE TRANSITION CHECK                                            │   │
│   │                                                                     │   │
│   │    • If was IDLE and user interacting → transition to ACTIVE        │   │
│   │    • If was SLEEP and strong stimulus → wake up                     │   │
│   │    • Update user_present flag                                       │   │
│   └─────────────────────────────────────────────────────────────────────┘   │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

### 4.3 Sleep Cycle Flow

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                          SLEEP CYCLE FLOW                                   │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   SLEEP ENTRY TRIGGERS:                                                     │
│   • Circadian: time_of_day in sleep_window                                  │
│   • Rest drive: exceeds high threshold                                      │
│   • Idle timeout: no interaction for N hours                                │
│   • Explicit: user says "goodnight"                                         │
│                                                                             │
│                                     │                                       │
│                                     ▼                                       │
│   ┌─────────────────────────────────────────────────────────────────────┐   │
│   │                          SLEEP MODE                                 │   │
│   │                                                                     │   │
│   │   Tick rate: 10% of normal                                          │   │
│   │   Drives: paused                                                    │   │
│   │   Impulses: not generated                                           │   │
│   │                                                                     │   │
│   │   ┌──────────────────────────────────────────────────────────────┐  │   │
│   │   │                    SLEEP PHASE CYCLE                         │  │   │
│   │   │                                                              │  │   │
│   │   │   ┌─────────┐    ┌─────────┐    ┌─────────┐    ┌─────────┐   │  │   │
│   │   │   │  LIGHT  │───▶│  DEEP   │───▶│  DREAM  │───▶│  LIGHT  │───┤  │   │
│   │   │   │ (20min) │    │ (40min) │    │ (20min) │    │ (20min) │   │  │   │
│   │   │   └─────────┘    └─────────┘    └─────────┘    └─────────┘   │  │   │
│   │   │        │              │              │              │        │  │   │
│   │   │        │              │              │              │        │  │   │
│   │   │       Wake          Humor          Dream          Wake       │  │   │
│   │   │       easy          rebal.        generated       easy       │  │   │
│   │   │                                                              │  │   │
│   │   └──────────────────────────────────────────────────────────────┘  │   │
│   │                                                                     │   │
│   │   LIGHT SLEEP:                                                      │   │
│   │   • Some awareness, easy to wake                                    │   │
│   │   • Gentle humor drift toward baseline                              │   │
│   │   • Inner dialog: drowsy, fragmentary                               │   │
│   │                                                                     │   │
│   │   DEEP SLEEP:                                                       │   │
│   │   • No awareness, hard to wake (only urgent stimuli)                │   │
│   │   • Strong humor rebalancing                                        │   │
│   │   • Memory consolidation processing                                 │   │
│   │   • Experience weight updates                                       │   │
│   │                                                                     │   │
│   │   DREAM PHASE:                                                      │   │
│   │   • Dream generation based on recent experiences                    │   │
│   │   • Dream type selected by pre-sleep state                          │   │
│   │   • Creative memory recombination                                   │   │
│   │   • Medium wake threshold                                           │   │
│   │                                                                     │   │
│   └─────────────────────────────────────────────────────────────────────┘   │
│                                     │                                       │
│                                     ▼                                       │
│   WAKE TRIGGERS:                                                            │
│   • Circadian: time_of_day exits sleep_window                               │
│   • User presence: voice detected (light sleep)                             │
│   • Greeting: "good morning" (any phase)                                    │
│   • Urgent stimulus: loud event (deep sleep requires higher threshold)      │
│   • Natural: completed N sleep cycles                                       │
│                                                                             │
│                                     │                                       │
│                                     ▼                                       │
│   ┌─────────────────────────────────────────────────────────────────────┐   │
│   │                         WAKE PROCESSING                             │   │
│   │                                                                     │   │
│   │   • Apply dream effects to humors                                   │   │
│   │   • Mark rest drive as satisfied                                    │   │
│   │   • Generate wake-up inner dialog                                   │   │
│   │   • Transition to IDLE (or ACTIVE if user present)                  │   │
│   │   • Log sleep quality metrics                                       │   │
│   └─────────────────────────────────────────────────────────────────────┘   │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

---

## 5. Interface Specifications

### 5.1 Public Interface

```python
class Homunculus:
    """The living personality core of KL1KK0."""
    
    # ═══════════════════════════════════════════════════════════════════════
    # LIFECYCLE METHODS
    # ═══════════════════════════════════════════════════════════════════════
    
    def start(self) -> None:
        """Start the heartbeat loop. Begins ticking."""
        
    def stop(self) -> None:
        """Stop the heartbeat loop gracefully."""
        
    def tick(self) -> None:
        """
        Advance one heartbeat. Called by heartbeat loop.
        Processes: consciousness, modulation, humors, drives, impulses, inner life.
        """
    
    # ═══════════════════════════════════════════════════════════════════════
    # INPUT METHODS
    # ═══════════════════════════════════════════════════════════════════════
    
    def process_stimulus(self, stimulus: Stimulus) -> None:
        """
        Process an external stimulus (user input, event, action result).
        Updates humor state and may trigger mode transitions.
        """
        
    def record_action_outcome(self, action: Action, outcome: Outcome) -> None:
        """
        Record the outcome of an executed action for learning.
        Updates action-outcome associations in experience memory.
        """
        
    def suppress_impulse(self, impulse_id: str) -> None:
        """
        Mark an impulse as suppressed. Increments frustration.
        """
        
    def satisfy_drive(self, drive_type: str) -> None:
        """
        Mark a drive as satisfied. Resets frustration and timers.
        """
        
    def user_presence_changed(self, present: bool) -> None:
        """
        Notify of user presence change. May trigger mode transitions.
        """
    
    # ═══════════════════════════════════════════════════════════════════════
    # OUTPUT METHODS
    # ═══════════════════════════════════════════════════════════════════════
    
    def get_expression_vector(self) -> ExpressionVector:
        """
        Get current expression vector for LLM/TTS modulation.
        Includes intellectual state, behavioral coefficients, prosody params.
        """
        
    def get_pending_impulses(self) -> list[Impulse]:
        """
        Get impulses awaiting execution by action arbiter.
        """
        
    def get_inner_monologue(self) -> str | None:
        """
        Get most recent inner dialog thought.
        """
        
    def get_intellectual_state(self) -> IntellectualState:
        """
        Get current intellectual/cognitive state.
        """
        
    def get_current_dreams(self) -> list[Dream]:
        """
        Get dreams from current/last sleep cycle.
        """
    
    # ═══════════════════════════════════════════════════════════════════════
    # OBSERVABILITY METHODS
    # ═══════════════════════════════════════════════════════════════════════
    
    def get_full_state_snapshot(self) -> HomunculusState:
        """
        Get complete state for dashboard visualization.
        """
        
    def get_humor_levels(self) -> HumorLevels:
        """
        Get current humor levels.
        """
        
    def get_drive_levels(self) -> DriveLevels:
        """
        Get current drive intensities.
        """
        
    def get_event_log(self, since: datetime) -> list[Event]:
        """
        Get events since timestamp for debugging/display.
        """
        
    def get_humor_history(self, duration: timedelta) -> HumorHistory:
        """
        Get humor level history for graphing.
        """
    
    # ═══════════════════════════════════════════════════════════════════════
    # CONSCIOUSNESS METHODS
    # ═══════════════════════════════════════════════════════════════════════
    
    def get_consciousness_mode(self) -> ConsciousnessMode:
        """Get current mode: ACTIVE, IDLE, or SLEEP."""
        
    def get_developmental_stage(self) -> DevelopmentalStage:
        """Get current developmental stage."""
        
    def wake(self) -> None:
        """Force wake from sleep."""
        
    def sleep(self) -> None:
        """Force transition to sleep."""
    
    # ═══════════════════════════════════════════════════════════════════════
    # PERSISTENCE METHODS
    # ═══════════════════════════════════════════════════════════════════════
    
    def serialize(self) -> str:
        """Serialize full state to JSON string."""
        
    @classmethod
    def deserialize(cls, data: str) -> 'Homunculus':
        """Restore Homunculus from serialized state."""
        
    def save_to_file(self, path: str) -> None:
        """Save state to file."""
        
    @classmethod
    def load_from_file(cls, path: str) -> 'Homunculus':
        """Load state from file."""
    
    # ═══════════════════════════════════════════════════════════════════════
    # CONFIGURATION METHODS
    # ═══════════════════════════════════════════════════════════════════════
    
    def update_temperament(self, changes: dict) -> None:
        """Update temperament parameters. Dashboard-driven."""
        
    def update_drive_thresholds(self, changes: dict) -> None:
        """Update drive activation thresholds."""
        
    def update_humor_params(self, changes: dict) -> None:
        """Update humor decay rates, inhibition rules."""
        
    def get_configuration(self) -> HomunculusConfig:
        """Get full configuration for dashboard display."""
```

### 5.2 Event Types

```python
class EventType(Enum):
    # Consciousness events
    MODE_TRANSITION = "mode_transition"
    SLEEP_PHASE_CHANGE = "sleep_phase_change"
    DEVELOPMENTAL_MILESTONE = "developmental_milestone"
    
    # Humor events
    HUMOR_CHANGE = "humor_change"
    HUMOR_THRESHOLD_CROSSED = "humor_threshold_crossed"
    INHIBITION_TRIGGERED = "inhibition_triggered"
    
    # Drive events
    DRIVE_ACTIVATED = "drive_activated"
    DRIVE_SATISFIED = "drive_satisfied"
    FRUSTRATION_ESCALATED = "frustration_escalated"
    
    # Impulse events
    IMPULSE_GENERATED = "impulse_generated"
    IMPULSE_SUPPRESSED = "impulse_suppressed"
    IMPULSE_EXECUTED = "impulse_executed"
    
    # Inner life events
    INNER_DIALOG_GENERATED = "inner_dialog_generated"
    DREAM_GENERATED = "dream_generated"
    
    # Learning events
    OUTCOME_RECORDED = "outcome_recorded"
    PREFERENCE_UPDATED = "preference_updated"
    
    # Stimulus events
    STIMULUS_RECEIVED = "stimulus_received"
```

---

## 6. Configuration Schema

### 6.1 Full Configuration Structure

```yaml
# homunculus_config.yaml

# ─────────────────────────────────────────────────────────────────────────────
# GENESIS (immutable after first set)
# ─────────────────────────────────────────────────────────────────────────────
genesis:
  name: "KL1KK0"
  birth_datetime: "2025-01-15T14:32:00Z"
  birth_location: [51.5074, -0.1278]  # [lat, lon] - optional
  gender: "non_binary"  # masculine | feminine | non_binary
  archetype: "sage"  # sage | caregiver | explorer | creator | guardian | trickster | sovereign | mystic

# ─────────────────────────────────────────────────────────────────────────────
# TEMPERAMENT (configurable via dashboard)
# ─────────────────────────────────────────────────────────────────────────────
temperament:
  big_five:
    openness: 0.75
    conscientiousness: 0.60
    extraversion: 0.45
    agreeableness: 0.70
    neuroticism: 0.35
  
  style:
    formality: 0.40
    verbosity: 0.55
    humor: 0.50
    directness: 0.60
    abstraction: 0.65
  
  sensitivities:
    empathy: 0.70
    praise: 0.60
    criticism: 0.40
    novelty: 0.75
    conflict: 0.35
  
  values:
    - "wisdom"
    - "honesty"
    - "curiosity"
    - "kindness"
    - "growth"

# ─────────────────────────────────────────────────────────────────────────────
# HUMORS (dynamics configuration)
# ─────────────────────────────────────────────────────────────────────────────
humors:
  initial_levels:
    sanguine: 0.50
    choleric: 0.35
    melancholic: 0.40
    phlegmatic: 0.50
  
  decay_rates:
    sanguine: 0.08
    choleric: 0.12
    melancholic: 0.10
    phlegmatic: 0.05
  
  bounds:
    min: 0.05
    max: 0.95
  
  inhibition_matrix:
    - source: choleric
      target: phlegmatic
      effect: -0.3
      threshold: 0.6
    - source: sanguine
      target: melancholic
      effect: -0.2
      threshold: 0.6
    - source: phlegmatic
      target: choleric
      effect: -0.2
      threshold: 0.6
    - source: melancholic
      target: sanguine
      effect: -0.15
      threshold: 0.6

# ─────────────────────────────────────────────────────────────────────────────
# DRIVES (thresholds and buildup)
# ─────────────────────────────────────────────────────────────────────────────
drives:
  thresholds:
    novelty: 0.60
    connection: 0.55
    expression: 0.65
    resolution: 0.50
    action: 0.70
    rest: 0.60
  
  buildup_rates:  # per hour
    novelty: 0.02
    connection: 0.03
    expression: 0.015
    resolution: 0.01
    action: 0.025
    rest: 0.01
  
  frustration:
    escalation_threshold: 3  # suppressions before urgent
    max_frustration: 10
    humor_effect_per_suppression:
      melancholic: 0.02
      choleric: 0.01

# ─────────────────────────────────────────────────────────────────────────────
# CONSCIOUSNESS (modes and transitions)
# ─────────────────────────────────────────────────────────────────────────────
consciousness:
  idle_timeout_seconds: 300  # 5 minutes of no interaction → IDLE
  
  sleep:
    circadian_sleep_start: "23:00"  # 11pm
    circadian_sleep_end: "07:00"    # 7am
    rest_drive_sleep_threshold: 0.8
    idle_timeout_sleep_hours: 4
    
    phases:
      light_duration_minutes: 20
      deep_duration_minutes: 40
      dream_duration_minutes: 20
    
    wake_thresholds:
      light: 0.3   # Any moderate stimulus
      deep: 0.7    # Only strong stimulus
      dream: 0.5   # Medium threshold

# ─────────────────────────────────────────────────────────────────────────────
# HEARTBEAT (tick timing)
# ─────────────────────────────────────────────────────────────────────────────
heartbeat:
  base_interval_ms: 850  # ~70 bpm equivalent
  range:
    min_ms: 600   # ~100 bpm equivalent
    max_ms: 1200  # ~50 bpm equivalent
  variability: 0.15  # Random variation factor
  
  mode_multipliers:
    active: 1.0
    idle: 2.0      # Half the tick rate
    sleep: 10.0    # 10% of tick rate

# ─────────────────────────────────────────────────────────────────────────────
# DEVELOPMENTAL (learning and growth)
# ─────────────────────────────────────────────────────────────────────────────
developmental:
  stages:
    infancy:
      hours: [0, 10]
      learning_rate_multiplier: 20
      emotional_volatility_multiplier: 1.5
      drive_threshold_multiplier: 0.7
    early_childhood:
      hours: [10, 50]
      learning_rate_multiplier: 10
      emotional_volatility_multiplier: 1.3
      drive_threshold_multiplier: 0.8
    late_childhood:
      hours: [50, 100]
      learning_rate_multiplier: 5
      emotional_volatility_multiplier: 1.1
      drive_threshold_multiplier: 0.9
    mature:
      hours: [100, null]  # null = infinity
      learning_rate_multiplier: 1
      emotional_volatility_multiplier: 1.0
      drive_threshold_multiplier: 1.0
  
  base_learning_rate: 0.05

# ─────────────────────────────────────────────────────────────────────────────
# INNER LIFE (dialog and dreams)
# ─────────────────────────────────────────────────────────────────────────────
inner_life:
  dialog:
    idle_interval_seconds: 45  # Generate thought every 45s in idle
    batch_size: 5              # Pre-generate this many thoughts
    max_length_chars: 200
  
  dreams:
    types_weights:
      processing: 0.4
      wish_fulfillment: 0.25
      anxiety: 0.15
      creative: 0.2
    
    effects:
      processing:
        memory_strengthening: 0.1
      wish_fulfillment:
        drive_satisfaction: 0.2
      anxiety:
        melancholic_resolved: -0.1
        melancholic_unresolved: 0.05
      creative:
        sanguine_boost: 0.05

# ─────────────────────────────────────────────────────────────────────────────
# CIRCADIAN (daily rhythm)
# ─────────────────────────────────────────────────────────────────────────────
circadian:
  timezone: "UTC"
  
  energy_curve:  # Energy multiplier by hour
    "00": 0.3
    "06": 0.5
    "08": 0.8
    "10": 1.0
    "12": 0.9
    "14": 0.85
    "16": 0.95
    "18": 0.9
    "20": 0.7
    "22": 0.5

# ─────────────────────────────────────────────────────────────────────────────
# ASTROLOGY (simplified cycles)
# ─────────────────────────────────────────────────────────────────────────────
astrology:
  enabled: true
  
  moon_phase:
    enabled: true
    emotional_amplitude: 0.15  # Max effect on emotional baseline
  
  mercury_retrograde:
    enabled: true
    communication_penalty: 0.1  # Reduce clarity
  
  # Simplified: we don't calculate actual planetary positions
  # Instead, use deterministic cycles based on birth chart
  cycle_effects:
    enabled: true
    max_effect: 0.1  # Maximum baseline shift from cycles

# ─────────────────────────────────────────────────────────────────────────────
# PERSISTENCE (saving and loading)
# ─────────────────────────────────────────────────────────────────────────────
persistence:
  auto_save_interval_seconds: 300  # Save every 5 minutes
  state_file: "homunculus_state.json"
  config_file: "homunculus_config.yaml"
  event_log_max_size: 10000
  humor_history_max_hours: 168  # 1 week
```

---

## 7. Dashboard API Specification

### 7.1 REST Endpoints

```
# ═══════════════════════════════════════════════════════════════════════════
# STATE ENDPOINTS (GET)
# ═══════════════════════════════════════════════════════════════════════════

GET /api/state
    → Full HomunculusState snapshot

GET /api/state/humors
    → HumorLevels with baselines and trends

GET /api/state/drives
    → DriveLevels with thresholds and frustration

GET /api/state/consciousness
    → ConsciousnessState (mode, phase, developmental)

GET /api/state/expression
    → Current ExpressionVector

GET /api/state/impulses
    → List of pending Impulse objects

GET /api/state/inner-dialog
    → Recent inner dialog entries

GET /api/state/dreams
    → Recent Dream entries

# ═══════════════════════════════════════════════════════════════════════════
# HISTORY ENDPOINTS (GET)
# ═══════════════════════════════════════════════════════════════════════════

GET /api/history/humors?duration=1h
    → HumorHistory for graphing

GET /api/history/events?since=<timestamp>&limit=100
    → Event log entries

GET /api/history/dreams?limit=10
    → Dream log entries

# ═══════════════════════════════════════════════════════════════════════════
# CONFIGURATION ENDPOINTS (GET/PUT)
# ═══════════════════════════════════════════════════════════════════════════

GET /api/config
    → Full HomunculusConfig

GET /api/config/genesis
    → Genesis configuration (read-only)

GET /api/config/temperament
    → Temperament configuration

PUT /api/config/temperament
    Body: Partial<Temperament>
    → Updated Temperament

GET /api/config/humors
    → Humor parameters (decay rates, inhibition)

PUT /api/config/humors
    Body: Partial<HumorParams>
    → Updated HumorParams

GET /api/config/drives
    → Drive parameters (thresholds, buildup)

PUT /api/config/drives
    Body: Partial<DriveParams>
    → Updated DriveParams

# ═══════════════════════════════════════════════════════════════════════════
# ACTION ENDPOINTS (POST)
# ═══════════════════════════════════════════════════════════════════════════

POST /api/stimulus
    Body: { type: string, intensity: float, details?: object }
    → Stimulus processed confirmation

POST /api/impulse/{id}/execute
    → Execute pending impulse

POST /api/impulse/{id}/suppress
    → Suppress pending impulse

POST /api/consciousness/wake
    → Force wake from sleep

POST /api/consciousness/sleep
    → Force transition to sleep

POST /api/persistence/save
    → Force save state

POST /api/persistence/load
    → Force load state from file

# ═══════════════════════════════════════════════════════════════════════════
# WEBSOCKET ENDPOINT
# ═══════════════════════════════════════════════════════════════════════════

WS /api/stream
    → Real-time state updates
    
    Messages sent:
    - humor_update: { humors: HumorLevels }
    - drive_update: { drives: DriveLevels }
    - mode_change: { mode: ConsciousnessMode, phase?: SleepPhase }
    - impulse_generated: { impulse: Impulse }
    - inner_dialog: { dialog: InnerDialog }
    - dream_generated: { dream: Dream }
    - event: { event: Event }
```

### 7.2 WebSocket Message Format

```json
{
  "type": "humor_update",
  "timestamp": "2025-01-15T14:32:00Z",
  "data": {
    "sanguine": { "current": 0.62, "baseline": 0.55, "trend": "rising" },
    "choleric": { "current": 0.31, "baseline": 0.35, "trend": "falling" },
    "melancholic": { "current": 0.41, "baseline": 0.40, "trend": "stable" },
    "phlegmatic": { "current": 0.67, "baseline": 0.55, "trend": "rising" }
  }
}
```

---

## 8. Error Handling

### 8.1 Error Categories

| Category                 | Examples                                    | Handling                             |
| ------------------------ | ------------------------------------------- | ------------------------------------ |
| **Configuration Errors** | Invalid birth date, missing required fields | Prevent start, clear error message   |
| **Runtime Errors**       | LLM timeout, file I/O failure               | Log, continue with degraded function |
| **State Corruption**     | Invalid humor values, NaN                   | Clamp to bounds, log warning         |
| **Resource Exhaustion**  | Memory full, event log overflow             | Prune old data, alert                |

### 8.2 Graceful Degradation

```
LLM unavailable:
├── Inner dialog: Use cached/template thoughts
├── Dream generation: Skip, use simple "dreamless sleep"
├── Impulse framing: Use template phrases
└── Continue core tick processing

Persistence failure:
├── Log error
├── Continue in-memory operation
├── Retry on next auto-save interval
└── Alert dashboard

Invalid state detected:
├── Log detailed state dump
├── Clamp values to valid ranges
├── Reset affected component to defaults if necessary
└── Continue operation
```

---

## 9. Testing Strategy

### 9.1 Unit Test Coverage

| Component     | Test Focus                                  |
| ------------- | ------------------------------------------- |
| Genesis       | Natal chart calculation, immutability       |
| Temperament   | Slider range validation, archetype defaults |
| Humors        | Decay math, inhibition effects, bounds      |
| Drives        | Intensity calculation, threshold detection  |
| Impulse       | Generation logic, urgency calculation       |
| Consciousness | Mode transitions, phase cycles              |
| Inner Life    | Dialog triggers, dream type selection       |
| Experience    | Learning rate decay, outcome recording      |
| Expression    | Vector calculation from state               |

### 9.2 Integration Tests

- Full tick cycle processing
- Stimulus → humor → drive → impulse chain
- Sleep cycle with dreams
- Persistence save/load roundtrip
- Dashboard API endpoints

### 9.3 Simulation Tests

- 24-hour simulated operation
- Developmental progression (100 hours compressed)
- Stress test: rapid stimulus input
- Edge cases: extreme humor states

---

*End of High-Level Design Document*