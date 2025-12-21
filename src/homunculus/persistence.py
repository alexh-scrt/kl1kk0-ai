"""
=============================================================================
PERSISTENCE MODULE - State Serialization and Storage
=============================================================================

This module handles saving and loading the Homunculus state to/from disk.
It ensures that the Homunculus can persist across restarts, maintaining
its personality development, memories, and current mood state.

PERSISTENCE PHILOSOPHY:
-----------------------
The Homunculus has three categories of data with different persistence needs:

1. IMMUTABLE DATA (Genesis):
   - Set once at creation, never changes
   - Stored in config file, not state file
   - Examples: name, birth_datetime, archetype

2. STABLE DATA (Temperament adjustments, learned traits):
   - Changes slowly over time through experience
   - Saved periodically and on shutdown
   - Examples: adjusted sensitivities, learned preferences

3. DYNAMIC DATA (Humors, Drives, Consciousness):
   - Changes frequently during operation
   - Saved periodically to minimize data loss
   - Examples: current mood, active drives, consciousness mode

STATE FILE STRUCTURE:
---------------------
The state is saved as JSON for human readability and easy debugging.
The structure mirrors the model hierarchy:

{
    "version": "1.0.0",
    "saved_at": "2025-01-15T14:32:00Z",
    "genesis": { ... },
    "temperament": { ... },
    "humors": { ... },
    "drives": { ... },
    "consciousness": { ... },
    "experience": { ... },
    "events": { ... }
}

RECOVERY STRATEGY:
------------------
If state file is corrupted or missing:
1. Log warning but don't crash
2. Create fresh state from configuration
3. Preserve any recoverable partial state
4. Mark as "fresh start" in event log

=============================================================================
"""

import json
import os
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Optional
import shutil

from pydantic import BaseModel

from .models.base import (
    Archetype, Gender, ZodiacSign, ConsciousnessMode, SleepPhase,
    DevelopmentalStage, Urgency, DreamType, DialogTrigger, EventType
)
from .models.genesis import Genesis, NatalChart
from .models.temperament import BigFive, StyleParams, Sensitivities, Temperament
from .models.humors import HumorLevel, HumorState
from .models.drives import Drive, DriveState
from .models.consciousness import (
    HeartbeatState, DevelopmentalState, ConsciousnessState
)
from .models.inner_life import InnerDialog, Dream, DreamLog
from .models.learning import Outcome, ActionOutcomeHistory, ExperienceMemory
from .models.events import Event, HumorSnapshot, DriveSnapshot, EventStore


# =============================================================================
# VERSION MANAGEMENT
# =============================================================================
# State file version for migration support

STATE_VERSION = "1.0.0"


# =============================================================================
# COMPLETE STATE MODEL
# =============================================================================

class HomunculusState(BaseModel):
    """
    Complete serializable state of a Homunculus instance.

    This model aggregates all dynamic and semi-dynamic state into a single
    structure that can be serialized to JSON and restored on startup.

    INCLUDED STATE:
    ---------------
    - genesis: Immutable identity (included for integrity verification)
    - temperament: Current personality configuration (may evolve)
    - humors: Current mood state (highly dynamic)
    - drives: Current drive levels and thresholds (dynamic)
    - consciousness: Current awareness mode and timing (dynamic)
    - experience: Learned behaviors and outcomes (semi-dynamic)
    - events: Recent event history (rolling window)
    - dreams: Dream log (grows over time)

    NOT INCLUDED:
    -------------
    - Configuration (loaded from YAML separately)
    - Expression Vector (computed from other state)
    - Active impulses (ephemeral, not persisted)

    Attributes:
        version: State file version for migration support
        saved_at: Timestamp of when state was saved
        genesis: Immutable identity data
        temperament: Current personality traits
        humors: Current humor/mood levels
        drives: Current drive states
        consciousness: Current awareness state
        experience: Learning and memory data
        events: Recent event history
        dreams: Dream log
    """
    version: str = STATE_VERSION
    saved_at: datetime

    # Core state components
    genesis: Genesis
    temperament: Temperament
    humors: HumorState
    drives: DriveState
    consciousness: ConsciousnessState
    experience: ExperienceMemory
    events: EventStore
    dreams: DreamLog

    model_config = {
        "json_encoders": {
            datetime: lambda v: v.isoformat(),
        }
    }


# =============================================================================
# STATE MANAGER CLASS
# =============================================================================

class StateManager:
    """
    Manages persistence operations for Homunculus state.

    Handles saving, loading, and backup of state files with proper
    error handling and recovery strategies.

    USAGE:
    ------
    ```python
    manager = StateManager(state_dir="/path/to/state")

    # Save state
    manager.save(homunculus_state)

    # Load state (returns None if not found)
    state = manager.load()

    # Create backup before risky operation
    manager.create_backup("before_upgrade")
    ```

    Attributes:
        state_dir: Directory for state files
        state_file: Path to main state file
        backup_dir: Directory for backup files
    """

    def __init__(
        self,
        state_dir: str | Path = "./data",
        state_filename: str = "homunculus_state.json"
    ):
        """
        Initialize the state manager.

        Args:
            state_dir: Directory to store state files
            state_filename: Name of the main state file
        """
        self.state_dir = Path(state_dir)
        self.state_file = self.state_dir / state_filename
        self.backup_dir = self.state_dir / "backups"

        # Ensure directories exist
        self.state_dir.mkdir(parents=True, exist_ok=True)
        self.backup_dir.mkdir(parents=True, exist_ok=True)

    def save(self, state: HomunculusState) -> bool:
        """
        Save state to disk.

        Performs an atomic write by writing to a temporary file first,
        then renaming. This prevents corruption if the process is
        interrupted during write.

        Args:
            state: Complete Homunculus state to save

        Returns:
            True if save succeeded, False otherwise
        """
        try:
            # Update save timestamp
            state.saved_at = datetime.now(timezone.utc)

            # Write to temporary file first (atomic write pattern)
            temp_file = self.state_file.with_suffix(".tmp")

            with open(temp_file, "w", encoding="utf-8") as f:
                json.dump(
                    state.model_dump(mode="json"),
                    f,
                    indent=2,
                    default=str,  # Handle any remaining non-serializable types
                )

            # Atomic rename (on POSIX systems)
            temp_file.replace(self.state_file)

            return True

        except Exception as e:
            # Log error but don't crash
            print(f"[PERSISTENCE] Error saving state: {e}")
            return False

    def load(self) -> Optional[HomunculusState]:
        """
        Load state from disk.

        Attempts to load and validate the state file. If the file
        doesn't exist or is invalid, returns None and the caller
        should create a fresh state.

        Returns:
            HomunculusState if successful, None otherwise
        """
        if not self.state_file.exists():
            print("[PERSISTENCE] No state file found, will create fresh state")
            return None

        try:
            with open(self.state_file, "r", encoding="utf-8") as f:
                data = json.load(f)

            # Check version for potential migration
            file_version = data.get("version", "0.0.0")
            if file_version != STATE_VERSION:
                data = self._migrate_state(data, file_version)

            # Validate and create state object
            state = HomunculusState.model_validate(data)
            return state

        except json.JSONDecodeError as e:
            print(f"[PERSISTENCE] State file corrupted: {e}")
            self._handle_corrupted_state()
            return None

        except Exception as e:
            print(f"[PERSISTENCE] Error loading state: {e}")
            return None

    def create_backup(self, label: str = "") -> Optional[Path]:
        """
        Create a backup of the current state file.

        Backups are named with timestamp and optional label for
        identification. Useful before risky operations like upgrades.

        Args:
            label: Optional label to add to backup filename

        Returns:
            Path to backup file, or None if no state to backup
        """
        if not self.state_file.exists():
            return None

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        label_part = f"_{label}" if label else ""
        backup_name = f"state_{timestamp}{label_part}.json"
        backup_path = self.backup_dir / backup_name

        try:
            shutil.copy2(self.state_file, backup_path)
            return backup_path
        except Exception as e:
            print(f"[PERSISTENCE] Backup failed: {e}")
            return None

    def restore_backup(self, backup_path: Path) -> bool:
        """
        Restore state from a backup file.

        Args:
            backup_path: Path to the backup file to restore

        Returns:
            True if restore succeeded, False otherwise
        """
        if not backup_path.exists():
            print(f"[PERSISTENCE] Backup not found: {backup_path}")
            return False

        try:
            shutil.copy2(backup_path, self.state_file)
            return True
        except Exception as e:
            print(f"[PERSISTENCE] Restore failed: {e}")
            return False

    def list_backups(self) -> list[Path]:
        """
        List all available backup files.

        Returns:
            List of backup file paths, sorted by modification time (newest first)
        """
        backups = list(self.backup_dir.glob("state_*.json"))
        return sorted(backups, key=lambda p: p.stat().st_mtime, reverse=True)

    def cleanup_old_backups(self, keep_count: int = 10) -> int:
        """
        Remove old backups, keeping only the most recent ones.

        Args:
            keep_count: Number of recent backups to keep

        Returns:
            Number of backups removed
        """
        backups = self.list_backups()
        to_remove = backups[keep_count:]

        removed = 0
        for backup in to_remove:
            try:
                backup.unlink()
                removed += 1
            except Exception:
                pass

        return removed

    def _migrate_state(self, data: dict, from_version: str) -> dict:
        """
        Migrate state data from an older version.

        This method handles version upgrades by applying necessary
        transformations to the state data.

        Args:
            data: Raw state data from file
            from_version: Version of the loaded state

        Returns:
            Migrated state data compatible with current version
        """
        # Version migration chain
        # Add migration steps as versions evolve

        # For now, just update version (no migrations needed yet)
        data["version"] = STATE_VERSION

        print(f"[PERSISTENCE] Migrated state from v{from_version} to v{STATE_VERSION}")
        return data

    def _handle_corrupted_state(self) -> None:
        """
        Handle a corrupted state file.

        Moves the corrupted file to backups for potential manual
        recovery, clearing the way for fresh state creation.
        """
        if self.state_file.exists():
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            corrupt_name = f"state_corrupted_{timestamp}.json"
            corrupt_path = self.backup_dir / corrupt_name

            try:
                shutil.move(str(self.state_file), str(corrupt_path))
                print(f"[PERSISTENCE] Corrupted state moved to: {corrupt_path}")
            except Exception:
                pass


# =============================================================================
# STATE FACTORY
# =============================================================================

def create_fresh_state(
    genesis: Genesis,
    temperament: Temperament,
    humors: HumorState,
    drives: DriveState,
) -> HomunculusState:
    """
    Create a fresh Homunculus state from initial configuration.

    Used when no saved state exists or when state is corrupted.
    Initializes all components to their default/starting values.

    Args:
        genesis: Immutable identity configuration
        temperament: Initial personality configuration
        humors: Initial humor/mood state
        drives: Initial drive state

    Returns:
        Fresh HomunculusState ready for use
    """
    now = datetime.now(timezone.utc)

    # Create initial consciousness state
    consciousness = ConsciousnessState(
        mode=ConsciousnessMode.ACTIVE,
        last_activity=now,
        sleep_phase=None,
        sleep_phase_start=None,
        heartbeat=HeartbeatState(
            last_beat=now,
            interval_ms=850,
        ),
        developmental=DevelopmentalState(
            stage=DevelopmentalStage.INFANCY,
            total_active_hours=0.0,
            stage_started_at=now,
        ),
    )

    # Create empty experience memory
    experience = ExperienceMemory(
        action_history={},
        total_actions=0,
        total_positive_outcomes=0,
        total_negative_outcomes=0,
    )

    # Create empty event store
    events = EventStore(
        events=[],
        humor_snapshots=[],
        drive_snapshots=[],
    )

    # Create empty dream log
    dreams = DreamLog(dreams=[])

    return HomunculusState(
        version=STATE_VERSION,
        saved_at=now,
        genesis=genesis,
        temperament=temperament,
        humors=humors,
        drives=drives,
        consciousness=consciousness,
        experience=experience,
        events=events,
        dreams=dreams,
    )


# =============================================================================
# CONVENIENCE FUNCTIONS
# =============================================================================

def save_state(state: HomunculusState, state_dir: str = "./data") -> bool:
    """
    Convenience function to save state to default location.

    Args:
        state: State to save
        state_dir: Directory for state files

    Returns:
        True if successful
    """
    manager = StateManager(state_dir=state_dir)
    return manager.save(state)


def load_state(state_dir: str = "./data") -> Optional[HomunculusState]:
    """
    Convenience function to load state from default location.

    Args:
        state_dir: Directory containing state files

    Returns:
        Loaded state or None
    """
    manager = StateManager(state_dir=state_dir)
    return manager.load()


# =============================================================================
# EVENT PERSISTENCE HELPERS
# =============================================================================

def append_event(
    events: EventStore,
    event: Event,
    max_events: int = 10000
) -> EventStore:
    """
    Append an event to the event store with size limiting.

    Maintains a rolling window of events, removing oldest when
    the maximum is exceeded.

    Args:
        events: Current event store
        event: New event to add
        max_events: Maximum events to retain

    Returns:
        Updated event store
    """
    new_events = events.events + [event]

    # Trim if necessary
    if len(new_events) > max_events:
        new_events = new_events[-max_events:]

    return EventStore(
        events=new_events,
        humor_snapshots=events.humor_snapshots,
        drive_snapshots=events.drive_snapshots,
    )


def append_humor_snapshot(
    events: EventStore,
    snapshot: HumorSnapshot,
    max_hours: int = 168  # 1 week
) -> EventStore:
    """
    Append a humor snapshot with time-based cleanup.

    Args:
        events: Current event store
        snapshot: New snapshot to add
        max_hours: Maximum age of snapshots to retain

    Returns:
        Updated event store
    """
    now = datetime.now(timezone.utc)
    cutoff = now.timestamp() - (max_hours * 3600)

    # Filter old snapshots and add new one
    new_snapshots = [
        s for s in events.humor_snapshots
        if s.timestamp.timestamp() > cutoff
    ] + [snapshot]

    return EventStore(
        events=events.events,
        humor_snapshots=new_snapshots,
        drive_snapshots=events.drive_snapshots,
    )
