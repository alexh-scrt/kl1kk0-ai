"""
=============================================================================
PERSISTENCE TESTS - State Serialization and Storage
=============================================================================

Tests for the persistence module including state saving, loading,
backup management, and recovery from corruption.

=============================================================================
"""

import pytest
import json
import tempfile
import shutil
from pathlib import Path
from datetime import datetime, timezone

from homunculus.persistence import (
    HomunculusState,
    StateManager,
    create_fresh_state,
    save_state,
    load_state,
    append_event,
    append_humor_snapshot,
    STATE_VERSION,
)
from homunculus.models.base import (
    Archetype, Gender, ConsciousnessMode, DevelopmentalStage, EventType
)
from homunculus.models.genesis import Genesis
from homunculus.models.temperament import BigFive, StyleParams, Sensitivities, Temperament
from homunculus.models.humors import HumorLevel, HumorState
from homunculus.models.drives import Drive, DriveState
from homunculus.models.events import Event, HumorSnapshot, EventStore


# =============================================================================
# FIXTURES
# =============================================================================

@pytest.fixture
def temp_dir():
    """Create a temporary directory for test state files."""
    dirpath = tempfile.mkdtemp()
    yield dirpath
    shutil.rmtree(dirpath)


@pytest.fixture
def test_genesis():
    """Create test genesis."""
    return Genesis(
        name="TestKL1KK0",
        birth_datetime=datetime(2025, 1, 15, 14, 32, 0, tzinfo=timezone.utc),
        gender=Gender.NON_BINARY,
        archetype=Archetype.SAGE,
    )


@pytest.fixture
def test_temperament():
    """Create test temperament."""
    return Temperament(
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


@pytest.fixture
def test_humors():
    """Create test humor state."""
    return HumorState(
        sanguine=HumorLevel(current=0.50, baseline=0.50, momentum=0.0),
        choleric=HumorLevel(current=0.35, baseline=0.35, momentum=0.0),
        melancholic=HumorLevel(current=0.40, baseline=0.40, momentum=0.0),
        phlegmatic=HumorLevel(current=0.50, baseline=0.50, momentum=0.0),
    )


@pytest.fixture
def test_drives():
    """Create test drive state."""
    return DriveState(
        novelty=Drive(current=0.3, threshold=0.6, frustration_count=0),
        connection=Drive(current=0.4, threshold=0.55, frustration_count=0),
        expression=Drive(current=0.2, threshold=0.65, frustration_count=0),
        resolution=Drive(current=0.5, threshold=0.50, frustration_count=0),
        action=Drive(current=0.3, threshold=0.70, frustration_count=0),
        rest=Drive(current=0.2, threshold=0.60, frustration_count=0),
    )


@pytest.fixture
def test_state(test_genesis, test_temperament, test_humors, test_drives):
    """Create a complete test state."""
    return create_fresh_state(
        genesis=test_genesis,
        temperament=test_temperament,
        humors=test_humors,
        drives=test_drives,
    )


# =============================================================================
# STATE MODEL TESTS
# =============================================================================

class TestHomunculusState:
    """Test HomunculusState model."""

    def test_state_has_version(self, test_state):
        """Test state includes version."""
        assert test_state.version == STATE_VERSION

    def test_state_has_timestamp(self, test_state):
        """Test state includes saved_at timestamp."""
        assert test_state.saved_at is not None

    def test_state_contains_all_components(self, test_state):
        """Test state contains all required components."""
        assert test_state.genesis is not None
        assert test_state.temperament is not None
        assert test_state.humors is not None
        assert test_state.drives is not None
        assert test_state.consciousness is not None
        assert test_state.experience is not None
        assert test_state.events is not None
        assert test_state.dreams is not None


# =============================================================================
# FRESH STATE TESTS
# =============================================================================

class TestCreateFreshState:
    """Test fresh state creation."""

    def test_creates_infancy_stage(
        self, test_genesis, test_temperament, test_humors, test_drives
    ):
        """Test fresh state starts in infancy."""
        state = create_fresh_state(
            test_genesis, test_temperament, test_humors, test_drives
        )
        assert state.consciousness.developmental.stage == DevelopmentalStage.INFANCY

    def test_creates_active_mode(
        self, test_genesis, test_temperament, test_humors, test_drives
    ):
        """Test fresh state starts in active mode."""
        state = create_fresh_state(
            test_genesis, test_temperament, test_humors, test_drives
        )
        assert state.consciousness.mode == ConsciousnessMode.ACTIVE

    def test_creates_empty_experience(
        self, test_genesis, test_temperament, test_humors, test_drives
    ):
        """Test fresh state has empty experience."""
        state = create_fresh_state(
            test_genesis, test_temperament, test_humors, test_drives
        )
        assert state.experience.total_actions == 0


# =============================================================================
# STATE MANAGER TESTS
# =============================================================================

class TestStateManager:
    """Test StateManager class."""

    def test_manager_creates_directories(self, temp_dir):
        """Test manager creates state and backup directories."""
        manager = StateManager(state_dir=temp_dir)
        assert Path(temp_dir).exists()
        assert (Path(temp_dir) / "backups").exists()

    def test_save_creates_file(self, temp_dir, test_state):
        """Test save creates state file."""
        manager = StateManager(state_dir=temp_dir)
        success = manager.save(test_state)

        assert success
        assert manager.state_file.exists()

    def test_save_and_load_round_trip(self, temp_dir, test_state):
        """Test state can be saved and loaded."""
        manager = StateManager(state_dir=temp_dir)
        manager.save(test_state)

        loaded = manager.load()

        assert loaded is not None
        assert loaded.genesis.name == test_state.genesis.name
        assert loaded.genesis.archetype == test_state.genesis.archetype

    def test_load_nonexistent_returns_none(self, temp_dir):
        """Test loading nonexistent state returns None."""
        manager = StateManager(state_dir=temp_dir)
        loaded = manager.load()
        assert loaded is None

    def test_load_corrupted_returns_none(self, temp_dir):
        """Test loading corrupted state returns None."""
        manager = StateManager(state_dir=temp_dir)

        # Create corrupted file
        manager.state_file.write_text("{ invalid json")

        loaded = manager.load()
        assert loaded is None


# =============================================================================
# BACKUP TESTS
# =============================================================================

class TestBackups:
    """Test backup functionality."""

    def test_create_backup(self, temp_dir, test_state):
        """Test creating a backup."""
        manager = StateManager(state_dir=temp_dir)
        manager.save(test_state)

        backup_path = manager.create_backup("test_backup")

        assert backup_path is not None
        assert backup_path.exists()
        assert "test_backup" in backup_path.name

    def test_create_backup_no_state(self, temp_dir):
        """Test backup returns None when no state exists."""
        manager = StateManager(state_dir=temp_dir)
        backup_path = manager.create_backup()
        assert backup_path is None

    def test_list_backups(self, temp_dir, test_state):
        """Test listing backups."""
        manager = StateManager(state_dir=temp_dir)
        manager.save(test_state)

        manager.create_backup("backup1")
        manager.create_backup("backup2")

        backups = manager.list_backups()
        assert len(backups) == 2

    def test_restore_backup(self, temp_dir, test_state):
        """Test restoring from backup."""
        manager = StateManager(state_dir=temp_dir)
        manager.save(test_state)
        backup_path = manager.create_backup("restore_test")

        # Modify and save different state
        test_state.genesis = Genesis(
            name="ModifiedKL1KK0",
            birth_datetime=datetime(2025, 1, 15, 14, 32, 0, tzinfo=timezone.utc),
            gender=Gender.MASCULINE,
            archetype=Archetype.EXPLORER,
        )
        manager.save(test_state)

        # Restore backup
        success = manager.restore_backup(backup_path)
        loaded = manager.load()

        assert success
        assert loaded.genesis.name == "TestKL1KK0"

    def test_cleanup_old_backups(self, temp_dir, test_state):
        """Test cleaning up old backups."""
        manager = StateManager(state_dir=temp_dir)
        manager.save(test_state)

        # Create many backups
        for i in range(15):
            manager.create_backup(f"backup_{i}")

        # Cleanup keeping only 5
        removed = manager.cleanup_old_backups(keep_count=5)

        assert removed == 10
        assert len(manager.list_backups()) == 5


# =============================================================================
# CONVENIENCE FUNCTION TESTS
# =============================================================================

class TestConvenienceFunctions:
    """Test save_state and load_state functions."""

    def test_save_state_convenience(self, temp_dir, test_state):
        """Test save_state convenience function."""
        success = save_state(test_state, state_dir=temp_dir)
        assert success
        assert (Path(temp_dir) / "homunculus_state.json").exists()

    def test_load_state_convenience(self, temp_dir, test_state):
        """Test load_state convenience function."""
        save_state(test_state, state_dir=temp_dir)
        loaded = load_state(state_dir=temp_dir)

        assert loaded is not None
        assert loaded.genesis.name == test_state.genesis.name


# =============================================================================
# EVENT HELPER TESTS
# =============================================================================

class TestEventHelpers:
    """Test event persistence helpers."""

    def test_append_event(self):
        """Test appending events to store."""
        events = EventStore(events=[], humor_snapshots=[], drive_snapshots=[])

        new_event = Event(
            type=EventType.STIMULUS,
            timestamp=datetime.now(timezone.utc),
            data={"test": "data"},
        )

        updated = append_event(events, new_event)
        assert len(updated.events) == 1

    def test_append_event_limits_size(self):
        """Test event append respects max size."""
        events = EventStore(events=[], humor_snapshots=[], drive_snapshots=[])

        # Add more than max
        for i in range(15):
            event = Event(
                type=EventType.MODE_CHANGE,
                timestamp=datetime.now(timezone.utc),
                data={"index": i},
            )
            events = append_event(events, event, max_events=10)

        assert len(events.events) == 10

    def test_append_humor_snapshot(self):
        """Test appending humor snapshots."""
        events = EventStore(events=[], humor_snapshots=[], drive_snapshots=[])

        snapshot = HumorSnapshot(
            timestamp=datetime.now(timezone.utc),
            sanguine=0.5,
            choleric=0.4,
            melancholic=0.3,
            phlegmatic=0.5,
        )

        updated = append_humor_snapshot(events, snapshot)
        assert len(updated.humor_snapshots) == 1


# =============================================================================
# SERIALIZATION TESTS
# =============================================================================

class TestStateSerialization:
    """Test state JSON serialization."""

    def test_state_to_json(self, test_state):
        """Test state can be serialized to JSON."""
        json_str = test_state.model_dump_json()
        assert json_str is not None
        assert len(json_str) > 0

    def test_state_from_json(self, test_state):
        """Test state can be deserialized from JSON."""
        json_str = test_state.model_dump_json()
        restored = HomunculusState.model_validate_json(json_str)

        assert restored.genesis.name == test_state.genesis.name
        assert restored.genesis.archetype == test_state.genesis.archetype

    def test_state_json_contains_version(self, test_state):
        """Test serialized JSON contains version."""
        data = json.loads(test_state.model_dump_json())
        assert "version" in data
        assert data["version"] == STATE_VERSION


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
