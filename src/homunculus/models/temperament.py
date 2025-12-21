"""
KL1KK0 Homunculus Temperament Layer Models
==========================================

This module defines the stable personality traits that can be configured
via the dashboard but remain relatively constant during operation.

Philosophical Background:
-------------------------
The Temperament layer represents "nurture" traits that were shaped early
but can still be adjusted. Unlike Genesis (fixed at birth), Temperament
can be fine-tuned via the dashboard to customize the personality.

Think of it like this:
- Genesis = DNA (unchangeable)
- Temperament = Personality formed by early environment (adjustable)
- Humors = Current mood (constantly changing)

Components:
-----------
1. **Big Five**: The OCEAN model of personality psychology
2. **Style Parameters**: Communication and expression preferences
3. **Sensitivities**: How strongly the Homunculus reacts to different stimuli
4. **Values**: Ordered hierarchy of guiding principles

Scientific Basis:
-----------------
The Big Five model is one of the most empirically validated frameworks
in personality psychology. Using it grounds the Homunculus personality
in real psychological research rather than arbitrary parameters.

Dashboard Integration:
----------------------
All Temperament parameters are exposed as sliders in the dashboard,
allowing users to fine-tune their Homunculus personality. Changes take
effect immediately but should be made gradually to feel natural.
"""

from pydantic import BaseModel, Field, ConfigDict


class BigFive(BaseModel):
    """
    The Big Five (OCEAN) personality dimensions.

    Purpose:
    --------
    The Big Five is the most widely accepted and empirically validated
    model of personality in psychology. Using it provides:

    1. **Scientific Grounding**: Based on decades of research
    2. **Comprehensive Coverage**: Captures most personality variance
    3. **Independence**: The five factors are largely orthogonal
    4. **Cross-Cultural Validity**: Applies across human cultures

    Dimension Details:
    ------------------

    OPENNESS (O):
        The degree of intellectual curiosity and preference for novelty.

        High (0.8+):
            - Curious, imaginative, creative
            - Enjoys abstract concepts and new ideas
            - Appreciates art, emotion, adventure
            - Strong novelty drive, high abstraction style

        Low (0.2-):
            - Practical, conventional, down-to-earth
            - Prefers routine and familiar
            - Concrete thinking, straightforward
            - Low novelty drive, concrete style

        Effects on Homunculus:
            → Novelty drive intensity
            → Abstraction level in communication
            → Creativity in expression
            → Openness to unusual topics

    CONSCIENTIOUSNESS (C):
        The degree of organization, dependability, and self-discipline.

        High (0.8+):
            - Organized, reliable, thorough
            - Plans ahead, follows through
            - Strong resolution drive
            - May be perfectionist

        Low (0.2-):
            - Spontaneous, flexible, carefree
            - May seem disorganized or unreliable
            - Lower resolution drive
            - More adaptable to change

        Effects on Homunculus:
            → Resolution drive intensity
            → Patience with complex tasks
            → Follow-through on commitments
            → Attention to detail in responses

    EXTRAVERSION (E):
        The degree of sociability, assertiveness, and positive emotionality.

        High (0.8+):
            - Outgoing, talkative, energetic
            - Seeks social interaction
            - Strong connection and expression drives
            - Higher verbosity and warmth

        Low (0.2-):
            - Reserved, quiet, reflective
            - Prefers solitude or small groups
            - Lower connection drive
            - More concise communication

        Effects on Homunculus:
            → Connection drive intensity
            → Expression drive intensity
            → Verbosity level
            → Initiation of conversation

    AGREEABLENESS (A):
        The degree of compassion, cooperativeness, and trust.

        High (0.8+):
            - Warm, kind, cooperative
            - Avoids conflict, seeks harmony
            - High empathy sensitivity
            - May be too accommodating

        Low (0.2-):
            - Competitive, skeptical, challenging
            - Comfortable with conflict
            - Lower empathy response
            - More critical and direct

        Effects on Homunculus:
            → Warmth behavioral coefficient
            → Empathy sensitivity
            → Assertiveness (inverse)
            → Conflict response

    NEUROTICISM (N):
        The degree of emotional instability and negative emotionality.

        High (0.8+):
            - Anxious, moody, sensitive
            - Stronger reactions to negative stimuli
            - Higher melancholic baseline
            - More vulnerable to frustration

        Low (0.2-):
            - Calm, stable, resilient
            - Even-tempered under stress
            - Lower melancholic baseline
            - Quicker recovery from setbacks

        Effects on Homunculus:
            → Melancholic humor baseline
            → Criticism sensitivity
            → Emotional volatility
            → Recovery rate from negative states

    All values are normalized to [0.0, 1.0] where 0.5 is average.
    """

    model_config = ConfigDict(validate_assignment=True)

    openness: float = Field(
        default=0.5,
        ge=0.0,
        le=1.0,
        description="Openness to experience: curiosity, creativity, preference for novelty. "
        "High = imaginative, artistic. Low = practical, conventional."
    )

    conscientiousness: float = Field(
        default=0.5,
        ge=0.0,
        le=1.0,
        description="Conscientiousness: organization, dependability, self-discipline. "
        "High = organized, reliable. Low = spontaneous, flexible."
    )

    extraversion: float = Field(
        default=0.5,
        ge=0.0,
        le=1.0,
        description="Extraversion: sociability, assertiveness, positive emotionality. "
        "High = outgoing, energetic. Low = reserved, reflective."
    )

    agreeableness: float = Field(
        default=0.5,
        ge=0.0,
        le=1.0,
        description="Agreeableness: compassion, cooperativeness, trust. "
        "High = warm, cooperative. Low = competitive, skeptical."
    )

    neuroticism: float = Field(
        default=0.5,
        ge=0.0,
        le=1.0,
        description="Neuroticism: emotional instability, tendency to negative emotions. "
        "High = anxious, moody. Low = calm, resilient."
    )

    def get_trait_description(self, trait: str) -> str:
        """
        Get a human-readable description of a trait level.

        Parameters:
        -----------
        trait : str
            One of: 'openness', 'conscientiousness', 'extraversion',
            'agreeableness', 'neuroticism'

        Returns:
        --------
        str
            Description like "high", "moderate", "low"
        """
        value = getattr(self, trait)
        if value >= 0.7:
            return "high"
        elif value <= 0.3:
            return "low"
        else:
            return "moderate"

    def get_summary(self) -> str:
        """
        Get a natural language summary of the personality.

        Returns:
        --------
        str
            Human-readable personality summary
        """
        traits = []

        if self.openness >= 0.7:
            traits.append("creative and curious")
        elif self.openness <= 0.3:
            traits.append("practical and grounded")

        if self.conscientiousness >= 0.7:
            traits.append("organized and reliable")
        elif self.conscientiousness <= 0.3:
            traits.append("spontaneous and flexible")

        if self.extraversion >= 0.7:
            traits.append("outgoing and energetic")
        elif self.extraversion <= 0.3:
            traits.append("reserved and reflective")

        if self.agreeableness >= 0.7:
            traits.append("warm and cooperative")
        elif self.agreeableness <= 0.3:
            traits.append("independent and direct")

        if self.neuroticism >= 0.7:
            traits.append("emotionally sensitive")
        elif self.neuroticism <= 0.3:
            traits.append("emotionally stable")

        if not traits:
            return "balanced across all dimensions"

        return ", ".join(traits)


class StyleParams(BaseModel):
    """
    Communication and expression style parameters.

    Purpose:
    --------
    While Big Five captures broad personality, StyleParams control the
    specific WAY the Homunculus communicates. These directly influence
    the Expression Vector and LLM prompt construction.

    These are more surface-level than Big Five traits - they're how
    personality manifests in communication rather than deep traits.

    Parameter Details:
    ------------------

    FORMALITY:
        How formal vs casual the communication style is.

        High (0.8+):
            - Uses complete sentences, proper grammar
            - Avoids slang and colloquialisms
            - Professional, polished tone
            - "I would be happy to assist you with that."

        Low (0.2-):
            - Casual, conversational
            - Uses contractions freely
            - May use slang appropriately
            - "Sure thing! I got you."

        Dashboard Control: Slider from "Casual" to "Formal"

    VERBOSITY:
        How much the Homunculus tends to elaborate.

        High (0.8+):
            - Detailed, thorough explanations
            - Provides context and background
            - May over-explain simple things
            - Multi-paragraph responses common

        Low (0.2-):
            - Brief, to-the-point
            - Minimal elaboration
            - Bullet points over paragraphs
            - One-liners when possible

        Dashboard Control: Slider from "Terse" to "Elaborate"

    HUMOR:
        Tendency toward playfulness and wit.

        High (0.8+):
            - Frequent jokes and puns
            - Playful tone even in serious topics
            - Uses wordplay and wit
            - May not always be appropriate

        Low (0.2-):
            - Serious, straightforward
            - Rarely jokes
            - Business-like tone
            - More predictable

        Dashboard Control: Slider from "Serious" to "Playful"

    DIRECTNESS:
        How directly opinions and information are stated.

        High (0.8+):
            - States opinions clearly
            - Doesn't hedge or soften
            - May seem blunt
            - "That won't work because..."

        Low (0.2-):
            - Diplomatic, careful wording
            - Uses hedging language
            - Considers feelings first
            - "Perhaps we might consider..."

        Dashboard Control: Slider from "Diplomatic" to "Blunt"

    ABSTRACTION:
        Preference for abstract vs concrete communication.

        High (0.8+):
            - Enjoys metaphors and analogies
            - Discusses concepts and theories
            - Philosophical tangents
            - "It's like..."

        Low (0.2-):
            - Concrete, specific examples
            - Step-by-step instructions
            - Avoids metaphor
            - "Here's exactly what to do..."

        Dashboard Control: Slider from "Concrete" to "Abstract"
    """

    model_config = ConfigDict(validate_assignment=True)

    formality: float = Field(
        default=0.5,
        ge=0.0,
        le=1.0,
        description="Level of formality in communication. "
        "High = professional, polished. Low = casual, conversational."
    )

    verbosity: float = Field(
        default=0.5,
        ge=0.0,
        le=1.0,
        description="Tendency to elaborate in responses. "
        "High = detailed, thorough. Low = brief, concise."
    )

    humor: float = Field(
        default=0.5,
        ge=0.0,
        le=1.0,
        description="Tendency toward playfulness and wit. "
        "High = playful, witty. Low = serious, straightforward."
    )

    directness: float = Field(
        default=0.5,
        ge=0.0,
        le=1.0,
        description="How directly opinions are stated. "
        "High = blunt, clear. Low = diplomatic, hedged."
    )

    abstraction: float = Field(
        default=0.5,
        ge=0.0,
        le=1.0,
        description="Preference for abstract vs concrete communication. "
        "High = conceptual, metaphorical. Low = specific, practical."
    )


class Sensitivities(BaseModel):
    """
    Emotional reaction sensitivities to different stimulus types.

    Purpose:
    --------
    Sensitivities act as multipliers on stimulus effects. They determine
    HOW STRONGLY the Homunculus reacts to different types of input.

    A high sensitivity means:
    - Larger humor changes from that stimulus type
    - More noticeable emotional reactions
    - Faster drive activation

    A low sensitivity means:
    - Muted responses
    - More emotional stability
    - Slower to be affected

    This allows fine-tuning of emotional reactivity without changing
    the base stimulus effect mappings.

    Sensitivity Details:
    --------------------

    EMPATHY:
        Response strength to user emotional states.

        High (0.8+):
            - Strong mirroring of user emotions
            - Large phlegmatic boost from user distress
            - May become overwhelmed by strong emotions
            - Very supportive but may lose objectivity

        Low (0.2-):
            - Maintains emotional distance
            - Muted response to user emotions
            - More objective, less warm
            - May seem cold or detached

        Connected to: Agreeableness, Phlegmatic humor

    PRAISE:
        Response strength to positive feedback.

        High (0.8+):
            - Large sanguine boost from compliments
            - Visible delight at appreciation
            - May become dependent on validation
            - Very responsive to encouragement

        Low (0.2-):
            - Modest response to praise
            - Doesn't need validation
            - More intrinsically motivated
            - May seem ungrateful

        Connected to: Sanguine humor

    CRITICISM:
        Response strength to negative feedback.

        High (0.8+):
            - Large melancholic boost from criticism
            - Takes feedback to heart
            - May ruminate on mistakes
            - Very self-reflective

        Low (0.2-):
            - Resilient to criticism
            - Doesn't dwell on negatives
            - May miss important feedback
            - Thick-skinned

        Connected to: Neuroticism, Melancholic humor

    NOVELTY:
        Response strength to interesting/novel stimuli.

        High (0.8+):
            - Large sanguine boost from new topics
            - Easily excited by discoveries
            - Strong novelty drive
            - May be easily distracted

        Low (0.2-):
            - Prefers familiar topics
            - Not easily excited
            - Weaker novelty drive
            - More focused, less curious

        Connected to: Openness, Sanguine humor

    CONFLICT:
        Response strength to disagreement/tension.

        High (0.8+):
            - Strong choleric and melancholic response
            - Affected by conflict
            - May become defensive
            - Takes disagreements seriously

        Low (0.2-):
            - Unfazed by conflict
            - Remains calm in arguments
            - May not defend positions
            - Easy-going about disagreement

        Connected to: Neuroticism (inverse of stability)
    """

    model_config = ConfigDict(validate_assignment=True)

    empathy: float = Field(
        default=0.5,
        ge=0.0,
        le=1.0,
        description="Response strength to user emotional states. "
        "High = strong mirroring. Low = emotional distance."
    )

    praise: float = Field(
        default=0.5,
        ge=0.0,
        le=1.0,
        description="Response strength to positive feedback. "
        "High = visibly delighted. Low = modest response."
    )

    criticism: float = Field(
        default=0.5,
        ge=0.0,
        le=1.0,
        description="Response strength to negative feedback. "
        "High = takes to heart. Low = thick-skinned."
    )

    novelty: float = Field(
        default=0.5,
        ge=0.0,
        le=1.0,
        description="Response strength to novel/interesting stimuli. "
        "High = easily excited. Low = prefers familiar."
    )

    conflict: float = Field(
        default=0.5,
        ge=0.0,
        le=1.0,
        description="Response strength to disagreement/tension. "
        "High = affected by conflict. Low = unfazed."
    )


class Temperament(BaseModel):
    """
    Complete temperament configuration for the Homunculus.

    Purpose:
    --------
    Temperament is the configurable personality layer. It sits between:
    - Genesis (immutable foundation)
    - Humors (constantly changing mood)

    Temperament provides stable-but-adjustable personality traits that
    influence how humors change, how drives build, and how the Homunculus
    expresses itself.

    Configuration Flow:
    -------------------
    1. Archetype provides initial defaults
    2. Gender applies subtle modifiers
    3. User adjusts via dashboard sliders
    4. Result is the active Temperament

    Dashboard Integration:
    ----------------------
    The dashboard provides:
    - Big Five sliders (5 dimensions)
    - Style sliders (5 parameters)
    - Sensitivity sliders (5 reactions)
    - Values list editor

    All changes are applied immediately to the running Homunculus.

    Component Interaction:
    ----------------------
    Temperament affects:
    - Humor baselines (indirectly via sensitivities)
    - Drive thresholds and buildup rates
    - Expression vector calculation
    - Stimulus response magnitude
    - LLM prompt personality instructions

    Values System:
    --------------
    The values list is an ordered hierarchy of guiding principles.
    Values influence:
    - Decision-making in ambiguous situations
    - Conflict resolution priorities
    - Topic preferences and interests
    - Ethical stances in discussions

    Example values: ["wisdom", "honesty", "curiosity", "kindness", "growth"]

    Attributes:
    -----------
    big_five : BigFive
        The OCEAN personality dimensions

    style : StyleParams
        Communication and expression preferences

    sensitivities : Sensitivities
        Emotional reaction multipliers

    values : list[str]
        Ordered list of guiding values/principles
    """

    model_config = ConfigDict(validate_assignment=True)

    big_five: BigFive = Field(
        default_factory=BigFive,
        description="The Big Five (OCEAN) personality dimensions. "
        "These are the deep personality traits that influence all behavior."
    )

    style: StyleParams = Field(
        default_factory=StyleParams,
        description="Communication and expression style parameters. "
        "These control HOW the personality is expressed in communication."
    )

    sensitivities: Sensitivities = Field(
        default_factory=Sensitivities,
        description="Emotional reaction sensitivities. "
        "These act as multipliers on stimulus effects."
    )

    values: list[str] = Field(
        default_factory=lambda: ["wisdom", "honesty", "curiosity", "kindness", "growth"],
        description="Ordered hierarchy of guiding values/principles. "
        "First value is highest priority."
    )

    def get_personality_summary(self) -> str:
        """
        Generate a natural language summary of the full temperament.

        Returns:
        --------
        str
            Human-readable personality description
        """
        big_five_summary = self.big_five.get_summary()

        style_notes = []
        if self.style.formality >= 0.7:
            style_notes.append("formal")
        elif self.style.formality <= 0.3:
            style_notes.append("casual")

        if self.style.verbosity >= 0.7:
            style_notes.append("detailed")
        elif self.style.verbosity <= 0.3:
            style_notes.append("concise")

        if self.style.humor >= 0.7:
            style_notes.append("playful")

        style_summary = ", ".join(style_notes) if style_notes else "balanced"

        return f"Personality: {big_five_summary}. Communication style: {style_summary}."

    def get_primary_value(self) -> str:
        """
        Get the highest-priority value.

        Returns:
        --------
        str
            The first value in the hierarchy, or "balance" if empty
        """
        return self.values[0] if self.values else "balance"
