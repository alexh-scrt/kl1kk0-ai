"""
=============================================================================
MODEL TESTS - Validation of Pydantic Data Models
=============================================================================

Tests for all Homunculus data models, ensuring proper validation,
serialization, and default values.

=============================================================================
"""

import pytest
from datetime import datetime, timezone
from pydantic import ValidationError

# Import all models
from homunculus.models.base import (
    Gender, Archetype, ZodiacSign, ConsciousnessMode, SleepPhase,
    DevelopmentalStage, Urgency, DreamType, DialogTrigger, StimulusType, EventType
)
from homunculus.models.genesis import Genesis, NatalChart
from homunculus.models.temperament import BigFive, StyleParams, Sensitivities, Temperament
from homunculus.models.humors import HumorLevel, HumorState, InhibitionRule, Stimulus
from homunculus.models.drives import Drive, DriveState, Impulse, ProposedAction
from homunculus.models.consciousness import HeartbeatState, DevelopmentalState, ConsciousnessState
from homunculus.models.inner_life import InnerDialog, Dream, DreamLog
from homunculus.models.expression import IntellectualState, BehavioralCoefficients, ExpressionVector
from homunculus.models.learning import Outcome, ActionOutcomeHistory, ExperienceMemory
from homunculus.models.events import Event, HumorSnapshot, DriveSnapshot, EventStore


# =============================================================================
# ENUM TESTS
# =============================================================================

class TestEnums:
    """Test all enumeration types."""

    def test_gender_values(self):
        """Verify Gender enum has expected values."""
        assert Gender.MASCULINE.value == "masculine"
        assert Gender.FEMININE.value == "feminine"
        assert Gender.NON_BINARY.value == "non_binary"

    def test_archetype_values(self):
        """Verify all 8 archetypes exist."""
        archetypes = list(Archetype)
        assert len(archetypes) == 8
        assert Archetype.SAGE in archetypes
        assert Archetype.CAREGIVER in archetypes
        assert Archetype.EXPLORER in archetypes
        assert Archetype.CREATOR in archetypes
        assert Archetype.GUARDIAN in archetypes
        assert Archetype.TRICKSTER in archetypes
        assert Archetype.SOVEREIGN in archetypes
        assert Archetype.MYSTIC in archetypes

    def test_zodiac_sign_order(self):
        """Verify zodiac signs are in correct order."""
        signs = list(ZodiacSign)
        assert signs[0] == ZodiacSign.ARIES
        assert signs[11] == ZodiacSign.PISCES
        assert len(signs) == 12

    def test_consciousness_modes(self):
        """Verify consciousness modes."""
        assert ConsciousnessMode.ACTIVE.value == "active"
        assert ConsciousnessMode.IDLE.value == "idle"
        assert ConsciousnessMode.SLEEP.value == "sleep"

    def test_sleep_phases(self):
        """Verify sleep phases."""
        phases = list(SleepPhase)
        assert len(phases) == 3
        assert SleepPhase.LIGHT in phases
        assert SleepPhase.DEEP in phases
        assert SleepPhase.DREAM in phases

    def test_developmental_stages(self):
        """Verify developmental stages."""
        stages = list(DevelopmentalStage)
        assert len(stages) == 4
        assert stages[0] == DevelopmentalStage.INFANCY
        assert stages[-1] == DevelopmentalStage.MATURE

    def test_urgency_levels(self):
        """Verify urgency levels from low to critical."""
        urgencies = list(Urgency)
        assert urgencies[0] == Urgency.LOW
        assert urgencies[-1] == Urgency.CRITICAL


# =============================================================================
# GENESIS TESTS
# =============================================================================

class TestGenesis:
    """Test Genesis (immutable identity) models."""

    def test_natal_chart_creation(self):
        """Test creating a natal chart with all planets."""
        chart = NatalChart(
            sun=ZodiacSign.CAPRICORN,
            moon=ZodiacSign.TAURUS,
            mercury=ZodiacSign.CAPRICORN,
            venus=ZodiacSign.SAGITTARIUS,
            mars=ZodiacSign.LEO,
            jupiter=ZodiacSign.TAURUS,
            saturn=ZodiacSign.PISCES,
        )
        assert chart.sun == ZodiacSign.CAPRICORN
        assert chart.moon == ZodiacSign.TAURUS

    def test_genesis_creation(self):
        """Test creating a Genesis with all required fields."""
        genesis = Genesis(
            name="TestKL1KK0",
            birth_datetime=datetime(2025, 1, 15, 14, 32, 0, tzinfo=timezone.utc),
            gender=Gender.NON_BINARY,
            archetype=Archetype.SAGE,
        )
        assert genesis.name == "TestKL1KK0"
        assert genesis.archetype == Archetype.SAGE
        assert genesis.natal_chart is None  # Optional

    def test_genesis_with_natal_chart(self):
        """Test Genesis with attached natal chart."""
        chart = NatalChart(
            sun=ZodiacSign.CAPRICORN,
            moon=ZodiacSign.TAURUS,
            mercury=ZodiacSign.CAPRICORN,
            venus=ZodiacSign.SAGITTARIUS,
            mars=ZodiacSign.LEO,
            jupiter=ZodiacSign.TAURUS,
            saturn=ZodiacSign.PISCES,
        )
        genesis = Genesis(
            name="TestKL1KK0",
            birth_datetime=datetime(2025, 1, 15, 14, 32, 0, tzinfo=timezone.utc),
            gender=Gender.NON_BINARY,
            archetype=Archetype.SAGE,
            natal_chart=chart,
        )
        assert genesis.natal_chart is not None
        assert genesis.natal_chart.sun == ZodiacSign.CAPRICORN


# =============================================================================
# TEMPERAMENT TESTS
# =============================================================================

class TestTemperament:
    """Test Temperament models."""

    def test_big_five_bounds(self):
        """Test Big Five traits accept values 0-1."""
        big_five = BigFive(
            openness=0.75,
            conscientiousness=0.60,
            extraversion=0.45,
            agreeableness=0.70,
            neuroticism=0.35,
        )
        assert 0 <= big_five.openness <= 1
        assert 0 <= big_five.neuroticism <= 1

    def test_big_five_validation(self):
        """Test Big Five rejects invalid values."""
        with pytest.raises(ValidationError):
            BigFive(
                openness=1.5,  # Invalid: > 1
                conscientiousness=0.60,
                extraversion=0.45,
                agreeableness=0.70,
                neuroticism=0.35,
            )

    def test_style_params_defaults(self):
        """Test StyleParams with default values."""
        style = StyleParams(
            formality=0.5,
            verbosity=0.5,
            humor=0.5,
            directness=0.5,
            abstraction=0.5,
        )
        assert style.formality == 0.5

    def test_temperament_composition(self):
        """Test Temperament composed of sub-models."""
        temperament = Temperament(
            big_five=BigFive(
                openness=0.75,
                conscientiousness=0.60,
                extraversion=0.45,
                agreeableness=0.70,
                neuroticism=0.35,
            ),
            style=StyleParams(
                formality=0.40,
                verbosity=0.55,
                humor=0.50,
                directness=0.60,
                abstraction=0.65,
            ),
            sensitivities=Sensitivities(
                empathy=0.70,
                praise=0.60,
                criticism=0.40,
                novelty=0.75,
                conflict=0.35,
            ),
            values=["wisdom", "honesty", "curiosity"],
        )
        assert temperament.big_five.openness == 0.75
        assert len(temperament.values) == 3


# =============================================================================
# HUMOR TESTS
# =============================================================================

class TestHumors:
    """Test Humor (mood) models."""

    def test_humor_level_creation(self):
        """Test HumorLevel with current, baseline, momentum."""
        humor = HumorLevel(
            current=0.55,
            baseline=0.50,
            momentum=0.02,
        )
        assert humor.current == 0.55
        assert humor.momentum == 0.02

    def test_humor_state_all_four(self):
        """Test HumorState contains all four classical humors."""
        state = HumorState(
            sanguine=HumorLevel(current=0.50, baseline=0.50, momentum=0.0),
            choleric=HumorLevel(current=0.35, baseline=0.35, momentum=0.0),
            melancholic=HumorLevel(current=0.40, baseline=0.40, momentum=0.0),
            phlegmatic=HumorLevel(current=0.50, baseline=0.50, momentum=0.0),
        )
        assert state.sanguine.current == 0.50
        assert state.phlegmatic.baseline == 0.50

    def test_stimulus_creation(self):
        """Test Stimulus event model."""
        stimulus = Stimulus(
            type=StimulusType.PRAISE,
            intensity=0.6,
            source="user_feedback",
        )
        assert stimulus.type == StimulusType.PRAISE
        assert stimulus.intensity == 0.6


# =============================================================================
# DRIVE TESTS
# =============================================================================

class TestDrives:
    """Test Drive and Impulse models."""

    def test_drive_creation(self):
        """Test Drive with threshold and frustration."""
        drive = Drive(
            current=0.45,
            threshold=0.60,
            frustration_count=0,
        )
        assert drive.current < drive.threshold
        assert drive.frustration_count == 0

    def test_drive_state_all_six(self):
        """Test DriveState contains all six drives."""
        state = DriveState(
            novelty=Drive(current=0.3, threshold=0.6, frustration_count=0),
            connection=Drive(current=0.4, threshold=0.55, frustration_count=0),
            expression=Drive(current=0.2, threshold=0.65, frustration_count=0),
            resolution=Drive(current=0.5, threshold=0.50, frustration_count=0),
            action=Drive(current=0.3, threshold=0.70, frustration_count=0),
            rest=Drive(current=0.2, threshold=0.60, frustration_count=0),
        )
        assert state.novelty.threshold == 0.6
        assert state.resolution.current == 0.5

    def test_impulse_creation(self):
        """Test Impulse with drive, urgency, and action."""
        action = ProposedAction(
            name="ask_question",
            description="Ask a curious follow-up question",
            parameters={"topic": "current_discussion"},
        )
        impulse = Impulse(
            drive_name="novelty",
            urgency=Urgency.MEDIUM,
            proposed_action=action,
        )
        assert impulse.drive_name == "novelty"
        assert impulse.urgency == Urgency.MEDIUM
        assert impulse.proposed_action.name == "ask_question"


# =============================================================================
# CONSCIOUSNESS TESTS
# =============================================================================

class TestConsciousness:
    """Test Consciousness state models."""

    def test_heartbeat_state(self):
        """Test HeartbeatState tracking."""
        state = HeartbeatState(
            last_beat=datetime.now(timezone.utc),
            interval_ms=850,
        )
        assert state.interval_ms == 850

    def test_developmental_state(self):
        """Test DevelopmentalState tracking."""
        state = DevelopmentalState(
            stage=DevelopmentalStage.INFANCY,
            total_active_hours=0.5,
            stage_started_at=datetime.now(timezone.utc),
        )
        assert state.stage == DevelopmentalStage.INFANCY
        assert state.total_active_hours == 0.5

    def test_consciousness_state_active(self):
        """Test ConsciousnessState in active mode."""
        now = datetime.now(timezone.utc)
        state = ConsciousnessState(
            mode=ConsciousnessMode.ACTIVE,
            last_activity=now,
            sleep_phase=None,
            sleep_phase_start=None,
            heartbeat=HeartbeatState(last_beat=now, interval_ms=850),
            developmental=DevelopmentalState(
                stage=DevelopmentalStage.INFANCY,
                total_active_hours=0.0,
                stage_started_at=now,
            ),
        )
        assert state.mode == ConsciousnessMode.ACTIVE
        assert state.sleep_phase is None

    def test_consciousness_state_sleeping(self):
        """Test ConsciousnessState in sleep mode."""
        now = datetime.now(timezone.utc)
        state = ConsciousnessState(
            mode=ConsciousnessMode.SLEEP,
            last_activity=now,
            sleep_phase=SleepPhase.DEEP,
            sleep_phase_start=now,
            heartbeat=HeartbeatState(last_beat=now, interval_ms=8500),
            developmental=DevelopmentalState(
                stage=DevelopmentalStage.MATURE,
                total_active_hours=100.0,
                stage_started_at=now,
            ),
        )
        assert state.mode == ConsciousnessMode.SLEEP
        assert state.sleep_phase == SleepPhase.DEEP


# =============================================================================
# INNER LIFE TESTS
# =============================================================================

class TestInnerLife:
    """Test Inner Life (dialog and dreams) models."""

    def test_inner_dialog_creation(self):
        """Test InnerDialog model."""
        dialog = InnerDialog(
            content="I wonder what they meant by that...",
            trigger=DialogTrigger.IDLE_THOUGHT,
            humor_snapshot={"sanguine": 0.5, "choleric": 0.3},
        )
        assert dialog.trigger == DialogTrigger.IDLE_THOUGHT
        assert "sanguine" in dialog.humor_snapshot

    def test_dream_creation(self):
        """Test Dream model."""
        dream = Dream(
            type=DreamType.PROCESSING,
            content="Reviewing the conversation about philosophy...",
            themes=["curiosity", "understanding"],
            intensity=0.6,
        )
        assert dream.type == DreamType.PROCESSING
        assert "curiosity" in dream.themes

    def test_dream_log(self):
        """Test DreamLog collection."""
        dreams = [
            Dream(
                type=DreamType.CREATIVE,
                content="Imagining a new way to explain complex ideas...",
                themes=["creativity"],
                intensity=0.5,
            ),
        ]
        log = DreamLog(dreams=dreams)
        assert len(log.dreams) == 1


# =============================================================================
# EXPRESSION TESTS
# =============================================================================

class TestExpression:
    """Test Expression Vector models."""

    def test_intellectual_state(self):
        """Test IntellectualState model."""
        state = IntellectualState(
            curiosity=0.7,
            confidence=0.6,
            playfulness=0.5,
            focus=0.65,
        )
        assert state.curiosity == 0.7

    def test_behavioral_coefficients(self):
        """Test BehavioralCoefficients model."""
        coeffs = BehavioralCoefficients(
            assertiveness=0.5,
            responsiveness=0.6,
            initiative=0.4,
        )
        assert coeffs.responsiveness == 0.6

    def test_expression_vector(self):
        """Test complete ExpressionVector."""
        vector = ExpressionVector(
            tone="warm",
            intellectual=IntellectualState(
                curiosity=0.7,
                confidence=0.6,
                playfulness=0.5,
                focus=0.65,
            ),
            behavioral=BehavioralCoefficients(
                assertiveness=0.5,
                responsiveness=0.6,
                initiative=0.4,
            ),
            style_modifiers={
                "formality": 0.4,
                "verbosity": 0.55,
            },
        )
        assert vector.tone == "warm"
        assert vector.intellectual.curiosity == 0.7


# =============================================================================
# LEARNING TESTS
# =============================================================================

class TestLearning:
    """Test Learning and Experience models."""

    def test_outcome_enum(self):
        """Test Outcome enum values."""
        assert Outcome.POSITIVE.value == "positive"
        assert Outcome.NEGATIVE.value == "negative"
        assert Outcome.NEUTRAL.value == "neutral"

    def test_action_outcome_history(self):
        """Test ActionOutcomeHistory model."""
        history = ActionOutcomeHistory(
            action_type="ask_question",
            positive_count=5,
            negative_count=1,
            neutral_count=2,
        )
        assert history.positive_count == 5
        assert history.total_count == 8

    def test_experience_memory(self):
        """Test ExperienceMemory model."""
        memory = ExperienceMemory(
            action_history={
                "ask_question": ActionOutcomeHistory(
                    action_type="ask_question",
                    positive_count=5,
                    negative_count=1,
                    neutral_count=2,
                ),
            },
            total_actions=8,
            total_positive_outcomes=5,
            total_negative_outcomes=1,
        )
        assert memory.total_actions == 8
        assert "ask_question" in memory.action_history


# =============================================================================
# EVENTS TESTS
# =============================================================================

class TestEvents:
    """Test Event and EventStore models."""

    def test_event_creation(self):
        """Test Event model."""
        event = Event(
            type=EventType.STIMULUS,
            timestamp=datetime.now(timezone.utc),
            data={"stimulus_type": "praise", "intensity": 0.6},
        )
        assert event.type == EventType.STIMULUS
        assert "stimulus_type" in event.data

    def test_humor_snapshot(self):
        """Test HumorSnapshot model."""
        snapshot = HumorSnapshot(
            timestamp=datetime.now(timezone.utc),
            sanguine=0.55,
            choleric=0.40,
            melancholic=0.35,
            phlegmatic=0.50,
        )
        assert snapshot.sanguine == 0.55

    def test_event_store(self):
        """Test EventStore collection."""
        store = EventStore(
            events=[
                Event(
                    type=EventType.MODE_CHANGE,
                    timestamp=datetime.now(timezone.utc),
                    data={"from": "active", "to": "idle"},
                ),
            ],
            humor_snapshots=[],
            drive_snapshots=[],
        )
        assert len(store.events) == 1


# =============================================================================
# SERIALIZATION TESTS
# =============================================================================

class TestSerialization:
    """Test JSON serialization of models."""

    def test_genesis_json_round_trip(self):
        """Test Genesis serializes and deserializes correctly."""
        genesis = Genesis(
            name="TestKL1KK0",
            birth_datetime=datetime(2025, 1, 15, 14, 32, 0, tzinfo=timezone.utc),
            gender=Gender.NON_BINARY,
            archetype=Archetype.SAGE,
        )
        json_str = genesis.model_dump_json()
        restored = Genesis.model_validate_json(json_str)
        assert restored.name == genesis.name
        assert restored.archetype == genesis.archetype

    def test_humor_state_json_round_trip(self):
        """Test HumorState serializes and deserializes correctly."""
        state = HumorState(
            sanguine=HumorLevel(current=0.50, baseline=0.50, momentum=0.01),
            choleric=HumorLevel(current=0.35, baseline=0.35, momentum=0.0),
            melancholic=HumorLevel(current=0.40, baseline=0.40, momentum=-0.02),
            phlegmatic=HumorLevel(current=0.50, baseline=0.50, momentum=0.0),
        )
        json_str = state.model_dump_json()
        restored = HumorState.model_validate_json(json_str)
        assert restored.sanguine.current == state.sanguine.current
        assert restored.melancholic.momentum == state.melancholic.momentum


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
