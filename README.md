# KL1KK0-AI
![Kl1kk0](./img/kl1kk0.png)
A personalized voice AI agent with an inner life — a continuously running personality core that generates its own motivations, moods, and impulses to act.

## Vision

> **Personality isn't a filter on output; it's the engine that generates the impulse to output in the first place.**

Unlike traditional AI assistants that are purely reactive, KL1KK0 possesses an **inner life**. It doesn't just respond differently based on personality settings — it actively *wants* things, *feels* states, and *initiates* actions based on its internal condition.

| Traditional AI Assistant | KL1KK0 |
|--------------------------|--------|
| Waits for user input | Has autonomous drives and impulses |
| Consistent personality | Mood varies based on internal state and stimuli |
| Stateless between sessions | Continuous inner life with memory and evolution |
| No sense of time or rhythm | Circadian cycles, sleep, dreams |
| Instant availability | May be sleeping, idle, or actively engaged |

## Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                        KL1KK0 SYSTEM                            │
├─────────────────────────────────────────────────────────────────┤
│  ┌──────────────────────────────────────────────────────────┐   │
│  │                    HOMUNCULUS                            │   │
│  │              (The Living Personality Core)               │   │
│  │                                                          │   │
│  │  • Generates mood, drives, impulses                      │   │
│  │  • Runs continuously with heartbeat                      │   │
│  │  • Has sleep/wake cycles and dreams                      │   │
│  │  • Learns from experience                                │   │
│  └──────────────────────────────────────────────────────────┘   │
│                           │                                     │
│                           ▼                                     │
│  ┌──────────────────────────────────────────────────────────┐   │
│  │                 MEMORY & EXPERIENCE                      │   │
│  │                                                          │   │
│  │  Layer 1: Common Memory (shared knowledge)               │   │
│  │  Layer 2: Personal Memory (per-user, private)            │   │
│  └──────────────────────────────────────────────────────────┘   │
│                           │                                     │
│                           ▼                                     │
│  ┌──────────────────────────────────────────────────────────┐   │
│  │              VOICE PIPELINE (STT ↔ TTS)                  │   │
│  │                                                          │   │
│  │  • Speaker identification                                │   │
│  │  • Streaming speech processing                           │   │
│  │  • Voice signature recognition                           │   │
│  └──────────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────────┘
```

## The Homunculus

The Homunculus is the **animating principle** of KL1KK0 — the inner spark that makes it feel alive. It is modeled after biological organisms:

| Biological Organism | Homunculus |
|---------------------|------------|
| Hormones & neurotransmitters | Humor levels (sanguine, choleric, melancholic, phlegmatic) |
| Homeostatic needs | Drives (novelty, connection, expression, rest) |
| Impulse to act | Generated impulses with proposed actions |
| Circadian rhythm | Day/night cycle with sleep |
| Dreams during REM | Dream generation during sleep |
| Personality traits | Temperament configuration |

### Consciousness Modes

| Mode | Description | Activity |
|------|-------------|----------|
| **ACTIVE** | Engaged with user | Full processing, all drives active |
| **IDLE** | Waiting, contemplating | Reduced rate, drives accumulating |
| **SLEEP** | Resting, dreaming | Minimal, humor rebalancing |

### Developmental Stages

| Stage | Hours | Learning Rate | Character |
|-------|-------|---------------|-----------|
| Infancy | 0-10 | 20x | High curiosity, simple responses |
| Early Childhood | 10-50 | 10x | Forming associations, developing preferences |
| Late Childhood | 50-100 | 5x | Personality stabilizing, opinions forming |
| Maturity | 100+ | 1x | Stable but adaptive |

## Technology Stack

| Component | Technology | Purpose |
|-----------|------------|---------|
| LLM | DeepSeek v3 via Ollama | Reasoning, response generation |
| STT | Whisper (local) | Speech-to-text |
| TTS | Kokoro (local) | Text-to-speech |
| Orchestration | LangGraph/LangChain | Agent workflow management |
| Vector Store | ChromaDB | Semantic memory storage |
| Knowledge Graph | Neo4j | Structured relationship storage |
| Web Search | Tavily | Real-time information retrieval |
| Language | Python 3 | Primary implementation |

## Deployment Model

- **Per-household dedicated server**: Each installation serves a small set of known users
- **Local-first processing**: All AI components run locally
- **Privacy-preserving**: Personal data stays on local infrastructure

## Key Features

### Four Humors System
Dynamic mood state responding to stimuli and time:
- **Sanguine** (Air) — Reward/Pleasure: optimism, enthusiasm
- **Choleric** (Fire) — Activation/Drive: energy, assertiveness
- **Melancholic** (Earth) — Stress/Vigilance: caution, analysis
- **Phlegmatic** (Water) — Bonding/Calm: peace, warmth

### Drive System
Needs generated from humor states:
- **Novelty** — Fetch news, explore topics, ask questions
- **Connection** — Initiate conversation, ask about user
- **Expression** — Share thoughts, tell stories
- **Resolution** — Revisit unfinished topics, seek closure
- **Action** — Propose tasks, offer help
- **Rest** — Wind down, suggest breaks

### Inner Life
- **Inner Dialog**: Observable thoughts during idle periods
- **Dreams**: Generated during sleep phases (processing, wish fulfillment, anxiety, creative)
- **Sleep Cycles**: Light → Deep → Dream → Light phases

### Dashboard
Real-time visualization and control:
- Humor gauges with baselines and trends
- Drive intensity bars with thresholds
- Temperament sliders (Big Five, communication style)
- Inner dialog stream
- Pending impulses
- Dream log
- Stimulus simulator

## Project Status

**Pre-Implementation Design Complete** (December 2025)

### POC Success Criteria
1. Homunculus runs continuously with observable state
2. Mood visibly changes based on interactions and time
3. Autonomous impulses generated when drives cross thresholds
4. Inner dialog observable during idle periods
5. Sleep/wake cycle with dream generation
6. Dashboard provides full observability and control
7. Learning occurs (action-outcome associations form)
8. Developmental progression visible over interaction hours

## Documentation

- [High-Level Summary](design/01%20hl%20summary.md) — Project vision and concepts
- [High-Level Design](design/02%20hl%20design.md) — Technical architecture and specifications

## License

TBD
