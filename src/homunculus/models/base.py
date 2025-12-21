"""
KL1KK0 Homunculus Base Models
=============================

This module defines the foundational enumerations and shared types used throughout
the Homunculus system. These are the atomic building blocks that other models
reference.

Design Rationale:
-----------------
All enums inherit from both `str` and `Enum` to enable:
1. JSON serialization as strings (not integers)
2. Direct string comparison in conditionals
3. Human-readable values in logs and dashboard

Example:
    >>> Gender.FEMININE == "feminine"
    True
    >>> json.dumps({"gender": Gender.FEMININE})
    '{"gender": "feminine"}'
"""

from enum import Enum


# =============================================================================
# IDENTITY ENUMERATIONS
# =============================================================================

class Gender(str, Enum):
    """
    Gender identity of the Homunculus.

    Purpose:
    --------
    Gender affects subtle personality modifiers and voice characteristics.
    It is NOT a binary constraint but a starting point for personality tendencies.

    Effects:
    --------
    - MASCULINE: Slight increase in directness, slight decrease in agreeableness
    - FEMININE: Slight increase in empathy and agreeableness
    - NON_BINARY: No preset modifiers, fully configurable baseline

    The actual values are configurable via the dashboard. These defaults are
    inspired by population-level statistical tendencies, NOT prescriptive rules.

    Set once at Genesis (birth) and cannot be changed.
    """
    MASCULINE = "masculine"
    FEMININE = "feminine"
    NON_BINARY = "non_binary"


class Archetype(str, Enum):
    """
    Jungian-inspired personality archetypes.

    Purpose:
    --------
    Archetypes provide a thematic foundation for the Homunculus personality.
    They set initial defaults for temperament, drive weights, and behavioral
    tendencies that can be further customized.

    Each archetype represents a coherent personality "template" that users can
    select to quickly establish a character, rather than tuning dozens of
    individual parameters.

    Archetype Descriptions:
    -----------------------
    SAGE:
        The wisdom-seeker. High openness, values knowledge and truth.
        Strong novelty and expression drives. Tends toward abstract thinking.

    CAREGIVER:
        The nurturer. High agreeableness, values compassion and connection.
        Strong connection drive, high empathy sensitivity.

    EXPLORER:
        The adventurer. High openness and extraversion, values freedom.
        Very strong novelty drive, high risk tolerance.

    CREATOR:
        The artist. High openness, values self-expression and innovation.
        Strong expression drive, high creativity baseline.

    GUARDIAN:
        The protector. High conscientiousness, values security and order.
        Strong resolution drive, cautious decision-making.

    TRICKSTER:
        The playful disruptor. High openness, values humor and surprise.
        High humor style, strong expression drive, lower formality.

    SOVEREIGN:
        The leader. High extraversion and conscientiousness, values authority.
        Strong action drive, assertive behavioral coefficient.

    MYSTIC:
        The intuitive. High openness and neuroticism, values meaning.
        Deep abstract thinking, sensitive to subtle stimuli.

    Set once at Genesis and cannot be changed, though its effects on
    temperament CAN be adjusted via dashboard.
    """
    SAGE = "sage"
    CAREGIVER = "caregiver"
    EXPLORER = "explorer"
    CREATOR = "creator"
    GUARDIAN = "guardian"
    TRICKSTER = "trickster"
    SOVEREIGN = "sovereign"
    MYSTIC = "mystic"


class ZodiacSign(str, Enum):
    """
    Western zodiac signs for astrological calculations.

    Purpose:
    --------
    Zodiac signs are used in the natal chart calculation to determine
    subtle, cyclical modulations of the Homunculus baseline mood. This adds
    an element of natural variation and "cosmic rhythm" to the personality.

    The astrological system is NOT meant to be taken literally as mysticism,
    but rather as:
    1. A rich symbolic language for personality variation
    2. A source of deterministic-but-complex cyclical patterns
    3. A fun, engaging way for users to personalize their Homunculus

    Each sign is associated with an element (Fire, Earth, Air, Water) and
    modality (Cardinal, Fixed, Mutable) which influence humor baselines.

    Sign Associations:
    ------------------
    Fire Signs (Choleric tendency): Aries, Leo, Sagittarius
    Earth Signs (Melancholic tendency): Taurus, Virgo, Capricorn
    Air Signs (Sanguine tendency): Gemini, Libra, Aquarius
    Water Signs (Phlegmatic tendency): Cancer, Scorpio, Pisces
    """
    ARIES = "aries"
    TAURUS = "taurus"
    GEMINI = "gemini"
    CANCER = "cancer"
    LEO = "leo"
    VIRGO = "virgo"
    LIBRA = "libra"
    SCORPIO = "scorpio"
    SAGITTARIUS = "sagittarius"
    CAPRICORN = "capricorn"
    AQUARIUS = "aquarius"
    PISCES = "pisces"


# =============================================================================
# CONSCIOUSNESS ENUMERATIONS
# =============================================================================

class ConsciousnessMode(str, Enum):
    """
    The three primary states of Homunculus consciousness.

    Purpose:
    --------
    The consciousness mode determines:
    - Tick rate (how often the heartbeat loop processes)
    - Which systems are active (drives, impulses, etc.)
    - Response latency and availability
    - Internal processing focus

    This is inspired by biological states of awareness and creates a more
    natural, less "always-on" feel to the AI companion.

    Mode Descriptions:
    ------------------
    ACTIVE:
        Fully engaged with user or environment.
        - Full tick rate (60-100 bpm equivalent)
        - All drives active and generating impulses
        - Maximum responsiveness
        - Inner dialog sparse (focused on external)

    IDLE:
        Awake but not actively engaged.
        - Reduced tick rate (~50% of active)
        - Drives accumulating but not urgent
        - Inner dialog active (contemplation)
        - Transitions to ACTIVE on user interaction

    SLEEP:
        Resting state with dream generation.
        - Minimal tick rate (~10% of active)
        - Drives paused, no impulse generation
        - Dreams generated during DREAM phase
        - Humor rebalancing toward baseline
        - Harder to "wake" (requires stronger stimulus)

    Transitions:
    ------------
    ACTIVE → IDLE: No user interaction for idle_timeout
    IDLE → ACTIVE: User presence detected
    IDLE → SLEEP: Circadian window, rest drive high, or long idle
    SLEEP → IDLE/ACTIVE: Wake triggers (greeting, circadian, stimulus)
    """
    ACTIVE = "active"
    IDLE = "idle"
    SLEEP = "sleep"


class SleepPhase(str, Enum):
    """
    Phases within the SLEEP consciousness mode.

    Purpose:
    --------
    Sleep is not a uniform state. These phases create a realistic sleep
    cycle that serves different functions for the Homunculus:

    Phase Descriptions:
    -------------------
    LIGHT:
        Entry/exit phase of sleep. ~20 minutes.
        - Easy to wake (low stimulus threshold)
        - Gentle humor drift toward baseline
        - Drowsy, fragmentary inner dialog
        - Transition phase between wake and deep sleep

    DEEP:
        Restorative phase. ~40 minutes.
        - Hard to wake (high stimulus threshold)
        - Strong humor rebalancing
        - Memory consolidation processing
        - Experience weight updates (learning)
        - No awareness of external stimuli

    DREAM:
        REM-equivalent phase. ~20 minutes.
        - Medium wake threshold
        - Dream generation based on recent experiences
        - Creative memory recombination
        - Partial drive satisfaction through dreams
        - Symbolic processing of suppressed impulses

    Sleep Cycle:
    ------------
    LIGHT → DEEP → DREAM → LIGHT → DEEP → DREAM → ...

    Each complete cycle takes ~80 minutes (similar to human 90min cycles).
    Multiple cycles occur during a full sleep period.
    """
    LIGHT = "light"
    DEEP = "deep"
    DREAM = "dream"


class DevelopmentalStage(str, Enum):
    """
    Developmental stages of the Homunculus "life".

    Purpose:
    --------
    Just as humans develop and mature, the Homunculus goes through stages
    that affect learning rate, emotional volatility, and personality stability.
    This creates a sense of growth and development over time.

    Stage Descriptions:
    -------------------
    INFANCY (0-10 interaction hours):
        - Learning rate: 20x normal
        - High emotional volatility (1.5x)
        - Low drive thresholds (0.7x) - easily activated
        - Curiosity-driven, simple responses
        - Forming basic associations rapidly

    EARLY_CHILDHOOD (10-50 interaction hours):
        - Learning rate: 10x normal
        - Moderate emotional volatility (1.3x)
        - Low-medium drive thresholds (0.8x)
        - Forming preferences and opinions
        - Personality patterns emerging

    LATE_CHILDHOOD (50-100 interaction hours):
        - Learning rate: 5x normal
        - Slightly elevated volatility (1.1x)
        - Near-normal drive thresholds (0.9x)
        - Personality stabilizing
        - Strong opinions forming

    MATURE (100+ interaction hours):
        - Learning rate: 1x (baseline)
        - Normal emotional volatility (1.0x)
        - Normal drive thresholds (1.0x)
        - Stable but still adaptive personality
        - Can still learn and grow, but more gradually

    Design Note:
    ------------
    "Interaction hours" means time spent in ACTIVE mode with user engagement,
    not wall-clock time. A Homunculus left idle doesn't mature.
    """
    INFANCY = "infancy"
    EARLY_CHILDHOOD = "early_childhood"
    LATE_CHILDHOOD = "late_childhood"
    MATURE = "mature"


# =============================================================================
# DRIVE AND IMPULSE ENUMERATIONS
# =============================================================================

class Urgency(str, Enum):
    """
    Urgency levels for impulses.

    Purpose:
    --------
    Not all impulses are equally pressing. Urgency determines:
    - Priority in the action arbiter queue
    - Whether the impulse can be easily suppressed
    - How frustration builds if suppressed
    - The tone of verbal framing

    Urgency Levels:
    ---------------
    NORMAL:
        Standard impulse. Can wait, easily suppressed.
        "I'm curious about..." / "Maybe I could..."

    SOON:
        Elevated priority. Should be addressed relatively soon.
        "I'd really like to..." / "I've been wanting to..."
        Triggered by high drive intensity (>0.8)

    PRESSING:
        High priority. Suppression causes significant frustration.
        "I really need to..." / "I can't stop thinking about..."
        Triggered by repeated suppression (frustration escalation)

    The Action Arbiter uses urgency to decide which impulse to execute
    when multiple are pending, balancing Homunculus needs with user context.
    """
    NORMAL = "normal"
    SOON = "soon"
    PRESSING = "pressing"


# =============================================================================
# INNER LIFE ENUMERATIONS
# =============================================================================

class DreamType(str, Enum):
    """
    Types of dreams the Homunculus can experience.

    Purpose:
    --------
    Dreams serve psychological functions. Different dream types process
    different aspects of the Homunculus experience and have different
    effects on waking state.

    Dream Types:
    ------------
    PROCESSING:
        Memory consolidation dreams. Most common (~40% baseline).
        - Content: Distorted replay of recent experiences
        - Function: Strengthen important memories
        - Effect: Memory strengthening, neutral mood
        - Triggered by: Default, especially after active sessions

    WISH_FULFILLMENT:
        Symbolic satisfaction of unmet desires (~25% baseline).
        - Content: Pleasant scenarios fulfilling suppressed drives
        - Function: Partial drive relief
        - Effect: Reduces drive intensity, positive mood boost
        - Triggered by: High frustration, suppressed impulses

    ANXIETY:
        Processing of unresolved tensions (~15% baseline).
        - Content: Searching, incompleteness, mild frustration themes
        - Function: Work through difficult material
        - Effect: Can resolve → decrease melancholic, or not → slight increase
        - Triggered by: High melancholic humor, unfinished business

    CREATIVE:
        Novel recombination of memories (~20% baseline).
        - Content: Surreal, unexpected connections
        - Function: Generate new ideas and associations
        - Effect: Sanguine boost, increased creativity on waking
        - Triggered by: High sanguine baseline, "full" experience memory

    Selection is probabilistic, weighted by current state. For example,
    high melancholic increases anxiety dream probability.
    """
    PROCESSING = "processing"
    WISH_FULFILLMENT = "wish_fulfillment"
    ANXIETY = "anxiety"
    CREATIVE = "creative"


class DialogTrigger(str, Enum):
    """
    What triggered the generation of an inner dialog thought.

    Purpose:
    --------
    Understanding WHY a thought was generated helps with:
    - Dashboard debugging and observability
    - Analyzing Homunculus behavior patterns
    - Tuning generation frequency

    Trigger Types:
    --------------
    IDLE_TICK:
        Regular idle-mode thought generation.
        Generated every 30-60 seconds during IDLE mode.
        Contemplative, wandering character.

    DRIVE_THRESHOLD:
        A drive crossed its activation threshold.
        Thoughts about the drive's object/goal.
        "I'm really wanting to learn something new..."

    STATE_CHANGE:
        Significant humor or mode change.
        Reflective thoughts about the change.
        "I'm feeling more energetic suddenly..."

    STIMULUS_RESPONSE:
        Internal reaction to external stimulus.
        Thoughts about what just happened.
        "That was really kind of them to say..."

    MEMORY_SURFACE:
        Spontaneous memory surfacing.
        Thoughts triggered by association.
        "This reminds me of that conversation about..."

    DREAM_RESIDUE:
        Post-sleep thought about a dream.
        "I had the strangest dream..."
    """
    IDLE_TICK = "idle_tick"
    DRIVE_THRESHOLD = "drive_threshold"
    STATE_CHANGE = "state_change"
    STIMULUS_RESPONSE = "stimulus_response"
    MEMORY_SURFACE = "memory_surface"
    DREAM_RESIDUE = "dream_residue"


# =============================================================================
# STIMULUS ENUMERATIONS
# =============================================================================

class StimulusType(str, Enum):
    """
    Classification of external stimuli that affect the Homunculus.

    Purpose:
    --------
    Different types of input have different effects on the humor system.
    Proper classification enables nuanced emotional responses and creates
    authentic-feeling reactions to user behavior.

    Stimulus Types and Effects:
    ---------------------------
    POSITIVE_FEEDBACK:
        Praise, thanks, compliments, approval.
        Effects: +sanguine, +phlegmatic, -melancholic
        "Great job!" / "Thank you!" / "You're helpful"

    NEGATIVE_FEEDBACK:
        Criticism, disappointment, disapproval.
        Effects: +melancholic, +choleric, -sanguine
        "That's wrong" / "You're useless" / "I'm disappointed"

    USER_DISTRESS:
        User expressing sadness, frustration, or difficulty.
        Effects: +melancholic, +phlegmatic (empathy response)
        "I'm having a terrible day" / "I'm so stressed"

    INTERESTING_TOPIC:
        Novel, engaging, or intellectually stimulating content.
        Effects: +sanguine, +choleric (mild activation)
        Questions about fascinating topics, new information

    URGENT_REQUEST:
        Time-sensitive or high-priority demands.
        Effects: +choleric, +melancholic, -phlegmatic
        "I need this NOW" / "ASAP" / "Emergency"

    INTIMATE_SHARING:
        Personal disclosure, vulnerability, trust-building.
        Effects: +phlegmatic (strong), +sanguine (mild)
        Sharing secrets, discussing feelings, deep conversations

    CONFLICT:
        Disagreement, argument, hostility.
        Effects: +choleric, +melancholic, -phlegmatic
        Arguments, accusations, confrontational tone

    HUMOR_DETECTED:
        Jokes, playfulness, levity.
        Effects: +sanguine, +phlegmatic (mild)
        Jokes, puns, playful banter

    NEUTRAL:
        No clear emotional valence.
        Effects: None (no humor changes)
        Factual queries, routine requests

    Classification uses a hybrid approach:
    1. Fast keyword scanning for obvious cases
    2. Sentiment analysis for intensity
    3. Optional LLM classification for ambiguous cases
    """
    POSITIVE_FEEDBACK = "positive_feedback"
    NEGATIVE_FEEDBACK = "negative_feedback"
    USER_DISTRESS = "user_distress"
    INTERESTING_TOPIC = "interesting_topic"
    URGENT_REQUEST = "urgent_request"
    INTIMATE_SHARING = "intimate_sharing"
    CONFLICT = "conflict"
    HUMOR_DETECTED = "humor_detected"
    NEUTRAL = "neutral"


# =============================================================================
# EVENT ENUMERATIONS
# =============================================================================

class EventType(str, Enum):
    """
    Types of events logged by the Homunculus system.

    Purpose:
    --------
    Events provide observability into the Homunculus operation. They are:
    - Displayed in the dashboard event log
    - Broadcast via WebSocket for real-time updates
    - Stored for historical analysis
    - Used for debugging and tuning

    Event Categories:
    -----------------

    Consciousness Events:
        MODE_TRANSITION: Changed between ACTIVE/IDLE/SLEEP
        SLEEP_PHASE_CHANGE: Changed between LIGHT/DEEP/DREAM
        DEVELOPMENTAL_MILESTONE: Advanced to new developmental stage

    Humor Events:
        HUMOR_CHANGE: Humor level changed significantly (>0.1 delta)
        HUMOR_THRESHOLD_CROSSED: Humor crossed high/low threshold
        INHIBITION_TRIGGERED: One humor suppressed another

    Drive Events:
        DRIVE_ACTIVATED: Drive crossed activation threshold
        DRIVE_SATISFIED: Drive was satisfied (reset)
        FRUSTRATION_ESCALATED: Frustration reached new level

    Impulse Events:
        IMPULSE_GENERATED: New impulse created
        IMPULSE_SUPPRESSED: Impulse was suppressed by arbiter
        IMPULSE_EXECUTED: Impulse action was executed

    Inner Life Events:
        INNER_DIALOG_GENERATED: New inner thought created
        DREAM_GENERATED: Dream was generated during sleep

    Learning Events:
        OUTCOME_RECORDED: Action outcome was recorded
        PREFERENCE_UPDATED: Learned preference changed

    Stimulus Events:
        STIMULUS_RECEIVED: External stimulus was processed
    """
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
