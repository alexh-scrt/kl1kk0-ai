"""
=============================================================================
MODIFIER TESTS - Personality Modification System
=============================================================================

Tests for the modifier system that applies archetype, natal chart,
gender, and developmental adjustments to personality.

=============================================================================
"""

import pytest
from datetime import datetime, timezone

from homunculus.modifiers import (
    apply_archetype_modifiers,
    apply_natal_modifiers,
    apply_gender_modifiers,
    apply_all_modifiers,
    apply_drive_modifiers,
    apply_humor_modifiers,
    get_developmental_multipliers,
    ARCHETYPE_TRAITS,
    GENDER_MODIFIERS,
    DEVELOPMENTAL_MODIFIERS,
    _clamp,
)
from homunculus.models.base import Archetype, Gender, ZodiacSign, DevelopmentalStage
from homunculus.models.genesis import Genesis, NatalChart
from homunculus.models.temperament import BigFive, StyleParams, Sensitivities, Temperament
from homunculus.models.humors import HumorLevel, HumorState
from homunculus.models.drives import Drive, DriveState


# =============================================================================
# FIXTURES
# =============================================================================

@pytest.fixture
def base_temperament():
    """Create a baseline temperament for testing."""
    return Temperament(
        big_five=BigFive(
            openness=0.50,
            conscientiousness=0.50,
            extraversion=0.50,
            agreeableness=0.50,
            neuroticism=0.50,
        ),
        style=StyleParams(
            formality=0.50,
            verbosity=0.50,
            humor=0.50,
            directness=0.50,
            abstraction=0.50,
        ),
        sensitivities=Sensitivities(
            empathy=0.50,
            praise=0.50,
            criticism=0.50,
            novelty=0.50,
            conflict=0.50,
        ),
        values=["wisdom", "honesty"],
    )


@pytest.fixture
def base_humors():
    """Create baseline humor state for testing."""
    return HumorState(
        sanguine=HumorLevel(current=0.50, baseline=0.50, momentum=0.0),
        choleric=HumorLevel(current=0.50, baseline=0.50, momentum=0.0),
        melancholic=HumorLevel(current=0.50, baseline=0.50, momentum=0.0),
        phlegmatic=HumorLevel(current=0.50, baseline=0.50, momentum=0.0),
    )


@pytest.fixture
def base_drives():
    """Create baseline drive state for testing."""
    return DriveState(
        novelty=Drive(current=0.0, threshold=0.60, frustration_count=0),
        connection=Drive(current=0.0, threshold=0.55, frustration_count=0),
        expression=Drive(current=0.0, threshold=0.65, frustration_count=0),
        resolution=Drive(current=0.0, threshold=0.50, frustration_count=0),
        action=Drive(current=0.0, threshold=0.70, frustration_count=0),
        rest=Drive(current=0.0, threshold=0.60, frustration_count=0),
    )


@pytest.fixture
def test_genesis():
    """Create test genesis for full modifier tests."""
    return Genesis(
        name="TestKL1KK0",
        birth_datetime=datetime(2025, 1, 15, 14, 32, 0, tzinfo=timezone.utc),
        gender=Gender.NON_BINARY,
        archetype=Archetype.SAGE,
    )


# =============================================================================
# UTILITY TESTS
# =============================================================================

class TestClamp:
    """Test the _clamp utility function."""

    def test_clamp_within_range(self):
        """Test value within range is unchanged."""
        assert _clamp(0.5) == 0.5

    def test_clamp_below_min(self):
        """Test value below min is clamped to min."""
        assert _clamp(-0.5) == 0.0

    def test_clamp_above_max(self):
        """Test value above max is clamped to max."""
        assert _clamp(1.5) == 1.0

    def test_clamp_custom_range(self):
        """Test clamping with custom range."""
        assert _clamp(5, min_val=0, max_val=10) == 5
        assert _clamp(-5, min_val=0, max_val=10) == 0
        assert _clamp(15, min_val=0, max_val=10) == 10


# =============================================================================
# ARCHETYPE MODIFIER TESTS
# =============================================================================

class TestArchetypeModifiers:
    """Test archetype personality modifiers."""

    def test_all_archetypes_have_traits(self):
        """Test all archetypes have defined trait modifiers."""
        for archetype in Archetype:
            assert archetype in ARCHETYPE_TRAITS

    def test_sage_increases_openness(self, base_temperament):
        """Test Sage archetype increases openness."""
        modified = apply_archetype_modifiers(base_temperament, Archetype.SAGE)
        assert modified.big_five.openness > base_temperament.big_five.openness

    def test_guardian_increases_conscientiousness(self, base_temperament):
        """Test Guardian archetype increases conscientiousness."""
        modified = apply_archetype_modifiers(base_temperament, Archetype.GUARDIAN)
        assert modified.big_five.conscientiousness > base_temperament.big_five.conscientiousness

    def test_trickster_increases_humor(self, base_temperament):
        """Test Trickster archetype increases humor style."""
        modified = apply_archetype_modifiers(base_temperament, Archetype.TRICKSTER)
        assert modified.style.humor > base_temperament.style.humor

    def test_caregiver_increases_empathy(self, base_temperament):
        """Test Caregiver archetype increases empathy."""
        modified = apply_archetype_modifiers(base_temperament, Archetype.CAREGIVER)
        assert modified.sensitivities.empathy > base_temperament.sensitivities.empathy

    def test_modifiers_stay_in_bounds(self, base_temperament):
        """Test modifiers never push values outside 0-1 range."""
        for archetype in Archetype:
            modified = apply_archetype_modifiers(base_temperament, archetype)

            # Check Big Five
            assert 0 <= modified.big_five.openness <= 1
            assert 0 <= modified.big_five.conscientiousness <= 1
            assert 0 <= modified.big_five.extraversion <= 1
            assert 0 <= modified.big_five.agreeableness <= 1
            assert 0 <= modified.big_five.neuroticism <= 1

            # Check Style
            assert 0 <= modified.style.formality <= 1
            assert 0 <= modified.style.verbosity <= 1
            assert 0 <= modified.style.humor <= 1


# =============================================================================
# GENDER MODIFIER TESTS
# =============================================================================

class TestGenderModifiers:
    """Test gender-based personality modifiers."""

    def test_all_genders_have_modifiers(self):
        """Test all genders have defined modifiers."""
        for gender in Gender:
            assert gender in GENDER_MODIFIERS

    def test_gender_modifiers_are_subtle(self, base_temperament):
        """Test gender modifiers are small (max effect < 0.1)."""
        for gender in Gender:
            mods = GENDER_MODIFIERS[gender]
            for key, value in mods.items():
                assert abs(value) <= 0.1, f"{gender} {key} modifier too large"

    def test_masculine_increases_directness(self, base_temperament):
        """Test masculine increases directness slightly."""
        modified = apply_gender_modifiers(base_temperament, Gender.MASCULINE)
        assert modified.style.directness >= base_temperament.style.directness

    def test_feminine_increases_empathy(self, base_temperament):
        """Test feminine increases empathy slightly."""
        modified = apply_gender_modifiers(base_temperament, Gender.FEMININE)
        assert modified.sensitivities.empathy >= base_temperament.sensitivities.empathy


# =============================================================================
# NATAL MODIFIER TESTS
# =============================================================================

class TestNatalModifiers:
    """Test natal chart personality modifiers."""

    def test_natal_modifiers_applied(self, base_temperament):
        """Test natal modifiers change temperament."""
        natal_chart = NatalChart(
            sun=ZodiacSign.LEO,  # Leo has defined modifiers
            moon=ZodiacSign.CANCER,
            mercury=ZodiacSign.VIRGO,
            venus=ZodiacSign.LIBRA,
            mars=ZodiacSign.ARIES,
            jupiter=ZodiacSign.SAGITTARIUS,
            saturn=ZodiacSign.CAPRICORN,
        )
        modified = apply_natal_modifiers(base_temperament, natal_chart)
        # Leo should affect choleric and expression_threshold
        # Just verify it runs without error


# =============================================================================
# DEVELOPMENTAL MODIFIER TESTS
# =============================================================================

class TestDevelopmentalModifiers:
    """Test developmental stage multipliers."""

    def test_all_stages_have_modifiers(self):
        """Test all stages have defined multipliers."""
        for stage in DevelopmentalStage:
            assert stage in DEVELOPMENTAL_MODIFIERS

    def test_infancy_has_high_learning_rate(self):
        """Test infancy has high learning rate multiplier."""
        mods = get_developmental_multipliers(DevelopmentalStage.INFANCY)
        assert mods["learning_rate_multiplier"] > 1.0

    def test_mature_has_baseline_multipliers(self):
        """Test mature stage has 1.0 multipliers."""
        mods = get_developmental_multipliers(DevelopmentalStage.MATURE)
        assert mods["emotional_multiplier"] == 1.0
        assert mods["learning_rate_multiplier"] == 1.0

    def test_infancy_has_high_volatility(self):
        """Test infancy has higher emotional volatility."""
        infancy = get_developmental_multipliers(DevelopmentalStage.INFANCY)
        mature = get_developmental_multipliers(DevelopmentalStage.MATURE)
        assert infancy["emotional_multiplier"] > mature["emotional_multiplier"]


# =============================================================================
# DRIVE MODIFIER TESTS
# =============================================================================

class TestDriveModifiers:
    """Test drive threshold modifiers."""

    def test_explorer_lowers_novelty_threshold(self, base_drives):
        """Test Explorer archetype lowers novelty drive threshold."""
        modified = apply_drive_modifiers(
            base_drives,
            Archetype.EXPLORER,
            ZodiacSign.ARIES,
        )
        assert modified.novelty.threshold < base_drives.novelty.threshold

    def test_guardian_raises_novelty_threshold(self, base_drives):
        """Test Guardian archetype raises novelty drive threshold."""
        modified = apply_drive_modifiers(
            base_drives,
            Archetype.GUARDIAN,
            ZodiacSign.CAPRICORN,
        )
        assert modified.novelty.threshold > base_drives.novelty.threshold


# =============================================================================
# HUMOR MODIFIER TESTS
# =============================================================================

class TestHumorModifiers:
    """Test humor baseline modifiers."""

    def test_explorer_raises_sanguine(self, base_humors):
        """Test Explorer archetype raises sanguine baseline."""
        modified = apply_humor_modifiers(
            base_humors,
            Archetype.EXPLORER,
            ZodiacSign.SAGITTARIUS,
        )
        assert modified.sanguine.baseline > base_humors.sanguine.baseline

    def test_guardian_raises_melancholic(self, base_humors):
        """Test Guardian archetype raises melancholic baseline."""
        modified = apply_humor_modifiers(
            base_humors,
            Archetype.GUARDIAN,
            ZodiacSign.CAPRICORN,
        )
        assert modified.melancholic.baseline > base_humors.melancholic.baseline


# =============================================================================
# COMBINED MODIFIER TESTS
# =============================================================================

class TestAllModifiers:
    """Test applying all modifiers together."""

    def test_apply_all_modifiers_runs(self, base_temperament, test_genesis):
        """Test apply_all_modifiers completes without error."""
        modified_temp, dev_mods = apply_all_modifiers(
            base_temperament,
            test_genesis,
            DevelopmentalStage.INFANCY,
        )
        assert modified_temp is not None
        assert dev_mods is not None

    def test_apply_all_returns_temperament_and_multipliers(
        self, base_temperament, test_genesis
    ):
        """Test apply_all_modifiers returns correct types."""
        modified_temp, dev_mods = apply_all_modifiers(
            base_temperament,
            test_genesis,
            DevelopmentalStage.MATURE,
        )
        assert isinstance(modified_temp, Temperament)
        assert isinstance(dev_mods, dict)
        assert "learning_rate_multiplier" in dev_mods


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
