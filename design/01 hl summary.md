# KL1KK0 Project: High-Level Summary

## Document Information
- **Version**: 1.0
- **Date**: December 2025
- **Status**: Pre-Implementation Design Complete

---

## 1. Project Vision

### 1.1 What is KL1KK0?

KL1KK0 is a personalized voice AI agent designed to deliver a human-like conversational experience. Unlike traditional AI assistants that are purely reactive, KL1KK0 possesses an **inner life** — a continuously running personality core that generates its own motivations, moods, and impulses to act.

### 1.2 Core Philosophy

The fundamental insight driving this project is:

> **Personality isn't a filter on output; it's the engine that generates the impulse to output in the first place.**

This means KL1KK0 doesn't just respond differently based on personality settings — it actively *wants* things, *feels* states, and *initiates* actions based on its internal condition.

### 1.3 Key Differentiators

| Traditional AI Assistant              | KL1KK0                                                   |
| ------------------------------------- | -------------------------------------------------------- |
| Waits for user input                  | Has autonomous drives and impulses                       |
| Consistent personality                | Mood varies based on internal state and external stimuli |
| Stateless between sessions            | Continuous inner life with memory and evolution          |
| Filters responses through personality | Personality generates the motivation to respond          |
| No sense of time or rhythm            | Circadian cycles, sleep, dreams                          |
| Instant availability                  | May be sleeping, idle, or actively engaged               |

---

## 2. Technical Architecture Overview

### 2.1 Deployment Model

- **Per-household dedicated server**: Each installation serves a small set of known users
- **Local-first processing**: Ollama for LLM, local Whisper for STT, local Kokoro for TTS
- **Privacy-preserving**: Personal data stays on local infrastructure

### 2.2 Core Technology Stack

| Component       | Technology             | Purpose                         |
| --------------- | ---------------------- | ------------------------------- |
| LLM             | DeepSeek v3 via Ollama | Reasoning, response generation  |
| STT             | Whisper (local)        | Speech-to-text                  |
| TTS             | Kokoro (local)         | Text-to-speech                  |
| Orchestration   | LangGraph/LangChain    | Agent workflow management       |
| Vector Store    | ChromaDB               | Semantic memory storage         |
| Knowledge Graph | Neo4j                  | Structured relationship storage |
| Web Search      | Tavily                 | Real-time information retrieval |
| Language        | Python 3               | Primary implementation language |

### 2.3 System Components

```
┌─────────────────────────────────────────────────────────────────┐
│                        KL1KK0 SYSTEM                            │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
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
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

---

## 3. The Homunculus: Core Concepts

### 3.1 What is the Homunculus?

The Homunculus is the **animating principle** of KL1KK0 — the inner spark that makes it feel alive. It is:

- An ever-living component that runs continuously
- The source of personality, mood, and motivation
- A biologically-inspired simulation of emotional and hormonal dynamics
- The driver of autonomous behavior

### 3.2 Biological Inspiration

The Homunculus is modeled after biological organisms:

```
BIOLOGICAL ORGANISM                    HOMUNCULUS
───────────────────                    ──────────
Hormones & neurotransmitters    →     Humor levels (sanguine, choleric, etc.)
Homeostatic needs               →     Drives (novelty, connection, etc.)
Impulse to act                  →     Generated impulses with proposed actions
Circadian rhythm                →     Day/night cycle with sleep
Dreams during REM               →     Dream generation during sleep
Learning from experience        →     Action-outcome association memory
Personality traits              →     Temperament configuration
```

### 3.3 Lifecycle States

```
┌─────────────┐     birthday set      ┌─────────────┐     traits set      ┌─────────────┐
│  DORMANT    │ ──────────────────▶   │  NASCENT    │ ─────────────────▶  │   ALIVE     │
│  (no soul)  │                       │ (soul seed) │                     │ (animated)  │
└─────────────┘                       └─────────────┘                     └─────────────┘
```

### 3.4 Consciousness Modes

| Mode       | Description            | Tick Rate                    | Drive Activity      |
| ---------- | ---------------------- | ---------------------------- | ------------------- |
| **ACTIVE** | Engaged with user      | Full (60-100 bpm equivalent) | All drives active   |
| **IDLE**   | Waiting, contemplating | Reduced (~50%)               | Drives accumulating |
| **SLEEP**  | Resting, dreaming      | Minimal (~10%)               | Paused, rebalancing |

---

## 4. Homunculus Architecture Layers

### 4.1 Genesis Layer (Immutable)

Set once at "birth," never changes:

- **Birth datetime**: Determines natal chart
- **Birth location**: Optional, affects astrological houses
- **Name**: The agent's identity
- **Gender**: Affects voice, pronouns, personality tendencies
- **Archetype**: Primary personality template (Sage, Caregiver, Explorer, etc.)
- **Natal chart**: Calculated from birth data

### 4.2 Temperament Layer (Configurable)

Stable traits that can be fine-tuned via dashboard:

- **Big Five personality dimensions**: Openness, Conscientiousness, Extraversion, Agreeableness, Neuroticism
- **Communication style**: Formality, verbosity, humor, directness, abstraction
- **Emotional sensitivities**: Empathy, praise, criticism, novelty, conflict response
- **Value hierarchy**: Ordered list of guiding values

### 4.3 Humors Layer (Dynamic)

Always in motion, responding to stimuli:

| Humor                   | Character        | High State               | Low State               |
| ----------------------- | ---------------- | ------------------------ | ----------------------- |
| **Sanguine** (Air)      | Reward/Pleasure  | Optimistic, enthusiastic | Flat, seeking novelty   |
| **Choleric** (Fire)     | Activation/Drive | Energetic, assertive     | Calm, patient           |
| **Melancholic** (Earth) | Stress/Vigilance | Cautious, analytical     | Confident, carefree     |
| **Phlegmatic** (Water)  | Bonding/Calm     | Peaceful, warm           | Detached, transactional |

**Key dynamics**:
- Humors respond to stimuli (user interactions, events)
- Humors decay toward baseline over time
- Humors inhibit/excite each other (e.g., high Choleric suppresses Phlegmatic)
- Baselines are modulated by astrological cycles and circadian rhythm

### 4.4 Drives Layer (Emergent)

Generated from humor deficits/excesses:

| Drive      | Source                         | Satisfaction Actions                      |
| ---------- | ------------------------------ | ----------------------------------------- |
| Novelty    | Low Sanguine                   | Fetch news, explore topics, ask questions |
| Connection | Low Phlegmatic                 | Initiate conversation, ask about user     |
| Expression | High Sanguine + Choleric       | Share thoughts, tell stories              |
| Resolution | High Melancholic               | Revisit unfinished topics, seek closure   |
| Action     | High Choleric                  | Propose tasks, offer help                 |
| Rest       | Circadian + sustained activity | Wind down, suggest break                  |

### 4.5 Expression Layer (Output)

What other systems consume:

- **Intellectual state**: Cognitive bandwidth, creativity, risk tolerance, patience
- **Behavioral coefficients**: Verbosity, warmth, assertiveness, playfulness, energy
- **Prosody parameters**: Speaking rate, pitch variance, warmth (for TTS)
- **Pending impulses**: Actions the Homunculus wants to take

---

## 5. Autonomous Behavior System

### 5.1 The Drive-Impulse-Action Loop

```
Internal State (humors)
        │
        ▼
Generates Drive (need/craving)
        │
        ▼
Drive crosses threshold
        │
        ▼
Impulse generated (proposed action)
        │
        ▼
Action Arbiter decides execution
        │
        ▼
Action executed (or suppressed)
        │
        ▼
Outcome affects humors (learning)
```

### 5.2 Impulse Structure

```
Impulse:
├── drive_type: "novelty"
├── intensity: 0.72
├── urgency: "normal" | "soon" | "pressing"
├── proposed_actions: [{ type, params, priority }, ...]
├── suppressible: true/false
└── verbal_framing: "I've been curious about..."
```

### 5.3 Frustration Mechanics

When impulses are repeatedly suppressed:
- Frustration counter increments
- Impulse intensity increases
- After N suppressions, impulse becomes "urgent"
- Prolonged frustration affects humors (increases Melancholic, Choleric)

---

## 6. Inner Life System

### 6.1 Inner Dialog

The Homunculus thinks to itself, observable via dashboard:

- **IDLE mode**: Generated every 30-60 seconds, contemplative and wandering
- **ACTIVE mode**: Sparse, only on significant events
- **SLEEP mode**: Dream narratives

**Character reflects current state**: High Sanguine = curious and associative, High Melancholic = reflective and worried, etc.

### 6.2 Sleep and Dreams

**Sleep phases** (simplified):
- Light Sleep → Deep Sleep → Dream Phase → Light Sleep (cycle)

**Dream types**:
| Type             | Source                    | Function                        |
| ---------------- | ------------------------- | ------------------------------- |
| Processing       | Recent experiences        | Memory consolidation            |
| Wish Fulfillment | Suppressed drives         | Partial drive satisfaction      |
| Anxiety          | Unresolved tensions       | Work through difficult material |
| Creative         | Random memory combination | Generate novel connections      |

**Sleep benefits**:
- Humors rebalance toward baseline
- Memory consolidation
- Experience integration
- Drive frustration partial relief

### 6.3 Developmental Stages

| Stage           | Hours  | Learning Rate | Character                                    |
| --------------- | ------ | ------------- | -------------------------------------------- |
| Infancy         | 0-10   | 20x           | High curiosity, simple responses             |
| Early Childhood | 10-50  | 10x           | Forming associations, developing preferences |
| Late Childhood  | 50-100 | 5x            | Personality stabilizing, opinions forming    |
| Maturity        | 100+   | 1x            | Stable but adaptive                          |

---

## 7. Memory Architecture

### 7.1 Two-Layer Memory Model

```
┌──────────────────────────────────────────────────────────────┐
│                    COMMON MEMORY (Layer 1)                   │
│                                                              │
│  • Web search results (Tavily)                               │
│  • General knowledge                                         │
│  • Shared experiences (anonymized)                           │
│  • ChromaDB: shared collection                               │
│  • Neo4j: public knowledge graph                             │
└──────────────────────────────────────────────────────────────┘

┌──────────────────────────────────────────────────────────────┐
│                  PERSONAL MEMORY (Layer 2)                   │
│                     (Per-user, private)                      │
│                                                              │
│  • User-shared facts and preferences                         │
│  • Conversation history                                      │
│  • Emotional context with this user                          │
│  • ChromaDB: user_{id} collection                            │
│  • Neo4j: user_{id} subgraph                                 │
└──────────────────────────────────────────────────────────────┘
```

### 7.2 Memory Interaction with Homunculus

- Recalling significant memories generates stimuli (nostalgia, connection)
- New memories are tagged with current humor state (mood-colored memories)
- Current mood biases memory retrieval (happy → happy memories)
- Significant memories can spontaneously surface as expression impulses
- Dreams incorporate memories, strengthening important ones

### 7.3 Memory Write Triggers

Information is committed to memory when:
- It's past the LLM training cutoff date
- It's personal information shared by the user
- It's new thoughts or ideas from the user
- It's significant emotional content

---

## 8. Voice Pipeline

### 8.1 Latency Challenge

Target: Real-time conversational feel

```
User speaks → [STT] → [LLM] → [TTS] → User hears
              ~300ms   ~500-2000ms   ~200ms
```

### 8.2 Latency Mitigation Strategies

- **Streaming STT**: Start processing before utterance ends
- **Streaming LLM**: Feed tokens to TTS as they arrive
- **Sentence-level TTS chunking**: Speak first sentence while generating second
- **Adaptive tick rate**: Reduce background processing during active conversation

### 8.3 Speaker Identification

For household scenario (small user set):
- Voice embedding extraction (SpeechBrain/Pyannote)
- User enrollment flow
- Continuous or per-session verification

---

## 9. Dashboard and Observability

### 9.1 Dashboard Purpose

- Real-time visualization of Homunculus state
- Fine-tuning of all configurable parameters
- Stimulus simulation for testing
- Event logging and history
- Dream and inner dialog observation

### 9.2 Key Dashboard Sections

1. **Status Bar**: Mode, developmental stage, heartbeat, moon phase
2. **Genesis**: Birth certificate (read-only)
3. **Humors**: Live gauges with baselines and trends
4. **Drives**: Intensity bars with thresholds, active flags
5. **Temperament**: Adjustable sliders for Big Five, style, sensitivities
6. **Inner Dialog**: Scrolling thought stream
7. **Pending Impulses**: Actions awaiting execution
8. **Expression Vector**: Live output coefficients
9. **Dream Log**: Recent dreams from sleep cycles
10. **Stimulus Simulator**: Send test stimuli
11. **Event Log**: Detailed system events

---

## 10. Design Decisions Summary

| Decision                | Choice                                        | Rationale                       |
| ----------------------- | --------------------------------------------- | ------------------------------- |
| Initialization          | Archetype defaults + empty experience         | Clean start with character      |
| Stimulus classification | Hybrid (keywords + classifier + LLM)          | Balance speed and nuance        |
| Gender expression       | Affects personality tendencies, configurable  | Authentic but not deterministic |
| Archetype influence     | Configurable via dashboard                    | Experimental flexibility        |
| Failure handling        | Experimental via dashboard                    | Need real-world testing         |
| Astrological fidelity   | Simplified cycles for POC                     | Can upgrade later               |
| Humor inhibition        | Configurable matrix                           | Needs experimentation           |
| Evolution boundaries    | Can exceed archetype                          | Organic growth                  |
| Observability           | Full transparency (both raw and interpreted)  | POC debugging needs             |
| Inner dialog            | Yes, observable, generated when idle          | Core to inner life feel         |
| Sleep and dreams        | Yes, full implementation                      | Completes biological metaphor   |
| Learning rate           | Fast→slow (10x→1x over 100 hours)             | Child-like development          |
| Heartbeat               | Adaptive, human range (50-100 bpm equivalent) | Organic feel                    |
| User presence           | Voice-based initially (like child calling)    | Natural interaction             |
| Impulse framing         | LLM-generated                                 | Natural expression              |

---

## 11. What's NOT In Scope for POC

- Multi-user support (single user for POC)
- Full astrological ephemeris (simplified cycles)
- Embedded childhood memories (future feature)
- Proximity/video presence detection (future)
- Cloud fallback (local-only for POC)
- Production security hardening

---

## 12. Success Criteria for POC

1. **Homunculus runs continuously** with observable state
2. **Mood visibly changes** based on interactions and time
3. **Autonomous impulses generated** when drives cross thresholds
4. **Inner dialog observable** during idle periods
5. **Sleep/wake cycle** with dream generation
6. **Dashboard provides full observability** and control
7. **Expression vector modulates** LLM responses
8. **Learning occurs** (action-outcome associations form)
9. **Developmental progression** visible over interaction hours

---

## 13. Next Steps

1. ✅ High-Level Summary (this document)
2. 📋 High-Level Design Document
3. 📋 Detailed Implementation Plan
4. 🚀 Implementation Phase 1: Core State
5. 🚀 Implementation Phase 2: Dynamics
6. 🚀 Implementation Phase 3: Drives & Impulses
7. 🚀 Implementation Phase 4: Consciousness
8. 🚀 Implementation Phase 5: Dashboard
9. 🚀 Implementation Phase 6: Integration

---

*End of High-Level Summary*