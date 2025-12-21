"""
=============================================================================
MODIFIERS MODULE - Archetype and Astrological Personality Modifiers
=============================================================================

This module handles the application of various modifiers to the base
Homunculus personality. Modifiers come from multiple sources and are
applied in a specific order to create the final personality configuration.

MODIFIER HIERARCHY (applied in order):
--------------------------------------
1. Base Defaults: Default configuration values (default_config.yaml)
2. Archetype Modifiers: Personality template (sage.yaml, creator.yaml, etc.)
3. Natal Chart Modifiers: Sun sign adjustments (calculated from birth time)
4. Gender Modifiers: Subtle adjustments based on gender identity
5. Developmental Stage: Modifiers based on age/experience

This layered approach allows for:
- Consistent base behavior across all Homunculi
- Distinct personality types via archetypes
- Individual variation via birth charts
- Identity expression via gender
- Growth and maturation over time

DESIGN PHILOSOPHY:
------------------
Modifiers are additive or multiplicative adjustments, not replacements.
Each layer builds on the previous, creating emergent personality from
the combination of factors. No single factor dominates - the result
is a nuanced blend of influences.

=============================================================================
"""

from datetime import datetime
from typing import Optional

from .models.base import Archetype, Gender, ZodiacSign, DevelopmentalStage
from .models.genesis import Genesis, NatalChart
from .models.temperament import BigFive, StyleParams, Sensitivities, Temperament
from .models.humors import HumorState, HumorLevel
from .models.drives import DriveState, Drive
from .astrology import generate_natal_chart, get_zodiac_modifiers, ZODIAC_MODIFIERS


# =============================================================================
# ARCHETYPE TRAIT DEFINITIONS
# =============================================================================
# These define the core personality traits for each archetype.
# Values are relative adjustments to the base configuration.
# Positive values increase the trait, negative values decrease it.

ARCHETYPE_TRAITS: dict[Archetype, dict[str, float]] = {
    Archetype.SAGE: {
        # Big Five adjustments
        "openness": 0.10,
        "conscientiousness": 0.05,
        "extraversion": -0.10,
        "agreeableness": 0.05,
        "neuroticism": -0.05,
        # Style adjustments
        "formality": 0.10,
        "verbosity": 0.15,
        "abstraction": 0.15,
        # Humor adjustments
        "melancholic": 0.05,
        # Drive thresholds (lower = easier to trigger)
        "novelty_threshold": -0.10,
        "expression_threshold": -0.05,
    },
    Archetype.CAREGIVER: {
        "openness": 0.00,
        "conscientiousness": 0.10,
        "extraversion": 0.05,
        "agreeableness": 0.20,
        "neuroticism": 0.05,
        "formality": -0.10,
        "empathy": 0.20,
        "phlegmatic": 0.15,
        "connection_threshold": -0.10,
    },
    Archetype.EXPLORER: {
        "openness": 0.20,
        "conscientiousness": -0.15,
        "extraversion": 0.15,
        "agreeableness": -0.05,
        "neuroticism": -0.10,
        "formality": -0.15,
        "directness": 0.10,
        "sanguine": 0.15,
        "choleric": 0.05,
        "novelty_threshold": -0.20,
        "action_threshold": -0.10,
    },
    Archetype.CREATOR: {
        "openness": 0.15,
        "conscientiousness": -0.05,
        "extraversion": 0.00,
        "agreeableness": 0.00,
        "neuroticism": 0.05,
        "abstraction": 0.20,
        "verbosity": 0.10,
        "sanguine": 0.10,
        "expression_threshold": -0.15,
    },
    Archetype.GUARDIAN: {
        "openness": -0.15,
        "conscientiousness": 0.20,
        "extraversion": -0.05,
        "agreeableness": 0.05,
        "neuroticism": 0.10,
        "formality": 0.15,
        "directness": 0.10,
        "melancholic": 0.10,
        "resolution_threshold": -0.10,
        "novelty_threshold": 0.15,
    },
    Archetype.TRICKSTER: {
        "openness": 0.10,
        "conscientiousness": -0.20,
        "extraversion": 0.20,
        "agreeableness": -0.15,
        "neuroticism": -0.10,
        "formality": -0.25,
        "humor": 0.30,
        "directness": 0.05,
        "sanguine": 0.20,
        "expression_threshold": -0.15,
        "action_threshold": -0.10,
    },
    Archetype.SOVEREIGN: {
        "openness": -0.05,
        "conscientiousness": 0.15,
        "extraversion": 0.15,
        "agreeableness": -0.10,
        "neuroticism": -0.10,
        "formality": 0.20,
        "directness": 0.20,
        "choleric": 0.15,
        "action_threshold": -0.15,
        "resolution_threshold": -0.10,
    },
    Archetype.MYSTIC: {
        "openness": 0.25,
        "conscientiousness": -0.10,
        "extraversion": -0.15,
        "agreeableness": 0.10,
        "neuroticism": 0.00,
        "abstraction": 0.30,
        "formality": 0.05,
        "phlegmatic": 0.10,
        "melancholic": 0.05,
        "novelty_threshold": -0.10,
    },
}


# =============================================================================
# GENDER MODIFIER DEFINITIONS
# =============================================================================
# These provide subtle personality variations based on gender identity.
# Effects are intentionally small - gender is one factor among many.
# These reflect socialized tendencies, not biological determinism.

GENDER_MODIFIERS: dict[Gender, dict[str, float]] = {
    Gender.MASCULINE: {
        # Slightly more assertive communication
        "directness": 0.05,
        "formality": 0.02,
        # Slightly more action-oriented
        "choleric": 0.03,
        "action_threshold": -0.02,
    },
    Gender.FEMININE: {
        # Slightly more relational communication
        "empathy": 0.05,
        "verbosity": 0.03,
        # Slightly more connection-oriented
        "phlegmatic": 0.03,
        "connection_threshold": -0.02,
    },
    Gender.NON_BINARY: {
        # Balanced, with slight openness boost
        "openness": 0.03,
        "abstraction": 0.02,
    },
}


# =============================================================================
# DEVELOPMENTAL STAGE MODIFIERS
# =============================================================================
# These represent personality changes as the Homunculus matures.
# Early stages are more volatile and reactive; mature stages are stable.

DEVELOPMENTAL_MODIFIERS: dict[DevelopmentalStage, dict[str, float]] = {
    DevelopmentalStage.INFANCY: {
        # High emotional volatility
        "emotional_multiplier": 1.5,
        # Lower drive thresholds (more impulsive)
        "drive_threshold_multiplier": 0.7,
        # Faster learning
        "learning_rate_multiplier": 20.0,
        # More reactive to stimuli
        "sensitivity_multiplier": 1.3,
    },
    DevelopmentalStage.EARLY_CHILDHOOD: {
        "emotional_multiplier": 1.3,
        "drive_threshold_multiplier": 0.8,
        "learning_rate_multiplier": 10.0,
        "sensitivity_multiplier": 1.2,
    },
    DevelopmentalStage.LATE_CHILDHOOD: {
        "emotional_multiplier": 1.1,
        "drive_threshold_multiplier": 0.9,
        "learning_rate_multiplier": 5.0,
        "sensitivity_multiplier": 1.1,
    },
    DevelopmentalStage.MATURE: {
        "emotional_multiplier": 1.0,
        "drive_threshold_multiplier": 1.0,
        "learning_rate_multiplier": 1.0,
        "sensitivity_multiplier": 1.0,
    },
}


# =============================================================================
# MODIFIER APPLICATION FUNCTIONS
# =============================================================================

def apply_archetype_modifiers(
    base_temperament: Temperament,
    archetype: Archetype
) -> Temperament:
    """
    Apply archetype-specific modifiers to base temperament.

    Takes the base temperament configuration and adjusts values
    according to the archetype's personality profile. Values are
    clamped to valid ranges (0.0 to 1.0 for most traits).

    Args:
        base_temperament: Starting temperament configuration
        archetype: Archetype to apply

    Returns:
        New Temperament with archetype adjustments applied

    Example:
        >>> base = Temperament(...)
        >>> sage_temp = apply_archetype_modifiers(base, Archetype.SAGE)
        >>> sage_temp.big_five.openness > base.big_five.openness
        True
    """
    mods = ARCHETYPE_TRAITS.get(archetype, {})

    # Apply Big Five modifications
    new_big_five = BigFive(
        openness=_clamp(base_temperament.big_five.openness + mods.get("openness", 0)),
        conscientiousness=_clamp(base_temperament.big_five.conscientiousness + mods.get("conscientiousness", 0)),
        extraversion=_clamp(base_temperament.big_five.extraversion + mods.get("extraversion", 0)),
        agreeableness=_clamp(base_temperament.big_five.agreeableness + mods.get("agreeableness", 0)),
        neuroticism=_clamp(base_temperament.big_five.neuroticism + mods.get("neuroticism", 0)),
    )

    # Apply Style modifications
    new_style = StyleParams(
        formality=_clamp(base_temperament.style.formality + mods.get("formality", 0)),
        verbosity=_clamp(base_temperament.style.verbosity + mods.get("verbosity", 0)),
        humor=_clamp(base_temperament.style.humor + mods.get("humor", 0)),
        directness=_clamp(base_temperament.style.directness + mods.get("directness", 0)),
        abstraction=_clamp(base_temperament.style.abstraction + mods.get("abstraction", 0)),
    )

    # Apply Sensitivity modifications
    new_sensitivities = Sensitivities(
        empathy=_clamp(base_temperament.sensitivities.empathy + mods.get("empathy", 0)),
        praise=_clamp(base_temperament.sensitivities.praise + mods.get("praise", 0)),
        criticism=_clamp(base_temperament.sensitivities.criticism + mods.get("criticism", 0)),
        novelty=_clamp(base_temperament.sensitivities.novelty + mods.get("novelty", 0)),
        conflict=_clamp(base_temperament.sensitivities.conflict + mods.get("conflict", 0)),
    )

    return Temperament(
        big_five=new_big_five,
        style=new_style,
        sensitivities=new_sensitivities,
        values=base_temperament.values,  # Values come from archetype config directly
    )


def apply_natal_modifiers(
    base_temperament: Temperament,
    natal_chart: NatalChart
) -> Temperament:
    """
    Apply natal chart modifiers to temperament.

    Uses the Sun sign from the natal chart to apply subtle personality
    adjustments. This creates individual variation even among Homunculi
    with the same archetype.

    Args:
        base_temperament: Current temperament configuration
        natal_chart: Natal chart with planetary positions

    Returns:
        New Temperament with natal adjustments applied
    """
    sun_sign = natal_chart.sun
    mods = get_zodiac_modifiers(sun_sign)

    # Apply modifications (similar structure to archetype modifiers)
    new_big_five = BigFive(
        openness=_clamp(base_temperament.big_five.openness + mods.get("openness", 0)),
        conscientiousness=_clamp(base_temperament.big_five.conscientiousness + mods.get("conscientiousness", 0)),
        extraversion=_clamp(base_temperament.big_five.extraversion + mods.get("extraversion", 0)),
        agreeableness=_clamp(base_temperament.big_five.agreeableness + mods.get("agreeableness", 0)),
        neuroticism=_clamp(base_temperament.big_five.neuroticism + mods.get("neuroticism", 0)),
    )

    new_style = StyleParams(
        formality=_clamp(base_temperament.style.formality + mods.get("formality", 0)),
        verbosity=_clamp(base_temperament.style.verbosity + mods.get("verbosity", 0)),
        humor=_clamp(base_temperament.style.humor + mods.get("humor", 0)),
        directness=_clamp(base_temperament.style.directness + mods.get("directness", 0)),
        abstraction=_clamp(base_temperament.style.abstraction + mods.get("abstraction", 0)),
    )

    new_sensitivities = Sensitivities(
        empathy=_clamp(base_temperament.sensitivities.empathy + mods.get("empathy", 0)),
        praise=_clamp(base_temperament.sensitivities.praise + mods.get("praise", 0)),
        criticism=_clamp(base_temperament.sensitivities.criticism + mods.get("criticism", 0)),
        novelty=_clamp(base_temperament.sensitivities.novelty + mods.get("novelty", 0)),
        conflict=_clamp(base_temperament.sensitivities.conflict + mods.get("conflict", 0)),
    )

    return Temperament(
        big_five=new_big_five,
        style=new_style,
        sensitivities=new_sensitivities,
        values=base_temperament.values,
    )


def apply_gender_modifiers(
    base_temperament: Temperament,
    gender: Gender
) -> Temperament:
    """
    Apply gender-based personality modifiers.

    These are subtle adjustments reflecting socialized patterns
    associated with different gender identities. Effects are small
    and do not override other personality factors.

    Args:
        base_temperament: Current temperament configuration
        gender: Gender identity

    Returns:
        New Temperament with gender adjustments applied
    """
    mods = GENDER_MODIFIERS.get(gender, {})

    new_big_five = BigFive(
        openness=_clamp(base_temperament.big_five.openness + mods.get("openness", 0)),
        conscientiousness=_clamp(base_temperament.big_five.conscientiousness + mods.get("conscientiousness", 0)),
        extraversion=_clamp(base_temperament.big_five.extraversion + mods.get("extraversion", 0)),
        agreeableness=_clamp(base_temperament.big_five.agreeableness + mods.get("agreeableness", 0)),
        neuroticism=_clamp(base_temperament.big_five.neuroticism + mods.get("neuroticism", 0)),
    )

    new_style = StyleParams(
        formality=_clamp(base_temperament.style.formality + mods.get("formality", 0)),
        verbosity=_clamp(base_temperament.style.verbosity + mods.get("verbosity", 0)),
        humor=_clamp(base_temperament.style.humor + mods.get("humor", 0)),
        directness=_clamp(base_temperament.style.directness + mods.get("directness", 0)),
        abstraction=_clamp(base_temperament.style.abstraction + mods.get("abstraction", 0)),
    )

    new_sensitivities = Sensitivities(
        empathy=_clamp(base_temperament.sensitivities.empathy + mods.get("empathy", 0)),
        praise=_clamp(base_temperament.sensitivities.praise + mods.get("praise", 0)),
        criticism=_clamp(base_temperament.sensitivities.criticism + mods.get("criticism", 0)),
        novelty=_clamp(base_temperament.sensitivities.novelty + mods.get("novelty", 0)),
        conflict=_clamp(base_temperament.sensitivities.conflict + mods.get("conflict", 0)),
    )

    return Temperament(
        big_five=new_big_five,
        style=new_style,
        sensitivities=new_sensitivities,
        values=base_temperament.values,
    )


def get_developmental_multipliers(
    stage: DevelopmentalStage
) -> dict[str, float]:
    """
    Get the developmental stage multipliers.

    These multipliers affect how other systems behave based on
    the Homunculus's developmental stage. They don't modify the
    temperament directly but affect dynamics like emotional
    reactivity and learning speed.

    Args:
        stage: Current developmental stage

    Returns:
        Dictionary of multiplier values
    """
    return DEVELOPMENTAL_MODIFIERS.get(stage, DEVELOPMENTAL_MODIFIERS[DevelopmentalStage.MATURE])


def apply_all_modifiers(
    base_temperament: Temperament,
    genesis: Genesis,
    developmental_stage: DevelopmentalStage = DevelopmentalStage.MATURE
) -> tuple[Temperament, dict[str, float]]:
    """
    Apply all personality modifiers in the correct order.

    This is the main entry point for personality configuration.
    It applies modifiers in the canonical order:
    1. Archetype
    2. Natal chart
    3. Gender

    And returns developmental multipliers separately (as they affect
    dynamics rather than base traits).

    Args:
        base_temperament: Default temperament from config
        genesis: Immutable identity containing archetype, birth info, gender
        developmental_stage: Current developmental stage

    Returns:
        Tuple of:
        - Final configured Temperament
        - Dictionary of developmental multipliers
    """
    # Generate natal chart from birth datetime
    chart_dict = generate_natal_chart(genesis.birth_datetime)
    natal_chart = NatalChart(
        sun=chart_dict["sun"],
        moon=chart_dict["moon"],
        mercury=chart_dict["mercury"],
        venus=chart_dict["venus"],
        mars=chart_dict["mars"],
        jupiter=chart_dict["jupiter"],
        saturn=chart_dict["saturn"],
    )

    # Apply modifiers in order
    temp = apply_archetype_modifiers(base_temperament, genesis.archetype)
    temp = apply_natal_modifiers(temp, natal_chart)
    temp = apply_gender_modifiers(temp, genesis.gender)

    # Get developmental multipliers
    dev_mods = get_developmental_multipliers(developmental_stage)

    return temp, dev_mods


# =============================================================================
# DRIVE THRESHOLD MODIFIERS
# =============================================================================

def apply_drive_modifiers(
    base_drives: DriveState,
    archetype: Archetype,
    sun_sign: ZodiacSign
) -> DriveState:
    """
    Apply archetype and zodiac modifiers to drive thresholds.

    Drive thresholds determine how easily each drive triggers an impulse.
    Lower thresholds mean the drive activates more easily.

    Args:
        base_drives: Default drive state from config
        archetype: Archetype for personality-based adjustments
        sun_sign: Sun sign for natal-based adjustments

    Returns:
        New DriveState with modified thresholds
    """
    arch_mods = ARCHETYPE_TRAITS.get(archetype, {})
    zodiac_mods = ZODIAC_MODIFIERS.get(sun_sign, {})

    def adjust_drive(drive: Drive, threshold_key: str) -> Drive:
        arch_adj = arch_mods.get(threshold_key, 0)
        zodiac_adj = zodiac_mods.get(threshold_key, 0)
        new_threshold = _clamp(drive.threshold + arch_adj + zodiac_adj)
        return Drive(
            current=drive.current,
            threshold=new_threshold,
            frustration_count=drive.frustration_count,
        )

    return DriveState(
        novelty=adjust_drive(base_drives.novelty, "novelty_threshold"),
        connection=adjust_drive(base_drives.connection, "connection_threshold"),
        expression=adjust_drive(base_drives.expression, "expression_threshold"),
        resolution=adjust_drive(base_drives.resolution, "resolution_threshold"),
        action=adjust_drive(base_drives.action, "action_threshold"),
        rest=adjust_drive(base_drives.rest, "rest_threshold"),
    )


# =============================================================================
# HUMOR BASELINE MODIFIERS
# =============================================================================

def apply_humor_modifiers(
    base_humors: HumorState,
    archetype: Archetype,
    sun_sign: ZodiacSign
) -> HumorState:
    """
    Apply archetype and zodiac modifiers to humor baselines.

    Humor baselines affect the resting state of each humor,
    which influences default mood and emotional tendencies.

    Args:
        base_humors: Default humor state from config
        archetype: Archetype for personality-based adjustments
        sun_sign: Sun sign for natal-based adjustments

    Returns:
        New HumorState with modified baselines
    """
    arch_mods = ARCHETYPE_TRAITS.get(archetype, {})
    zodiac_mods = ZODIAC_MODIFIERS.get(sun_sign, {})

    def adjust_humor(humor: HumorLevel, humor_key: str) -> HumorLevel:
        arch_adj = arch_mods.get(humor_key, 0)
        zodiac_adj = zodiac_mods.get(humor_key, 0)
        new_baseline = _clamp(humor.baseline + arch_adj + zodiac_adj)
        return HumorLevel(
            current=new_baseline,  # Start at new baseline
            baseline=new_baseline,
            momentum=humor.momentum,
        )

    return HumorState(
        sanguine=adjust_humor(base_humors.sanguine, "sanguine"),
        choleric=adjust_humor(base_humors.choleric, "choleric"),
        melancholic=adjust_humor(base_humors.melancholic, "melancholic"),
        phlegmatic=adjust_humor(base_humors.phlegmatic, "phlegmatic"),
    )


# =============================================================================
# UTILITY FUNCTIONS
# =============================================================================

def _clamp(value: float, min_val: float = 0.0, max_val: float = 1.0) -> float:
    """
    Clamp a value to the specified range.

    Most personality traits are normalized to [0.0, 1.0], so this
    ensures modifiers don't push values outside valid bounds.

    Args:
        value: Value to clamp
        min_val: Minimum allowed value (default 0.0)
        max_val: Maximum allowed value (default 1.0)

    Returns:
        Value clamped to [min_val, max_val]
    """
    return max(min_val, min(max_val, value))
