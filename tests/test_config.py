"""
=============================================================================
CONFIGURATION TESTS - Configuration Loading and Validation
=============================================================================

Tests for the configuration system including YAML loading,
archetype merging, and validation.

=============================================================================
"""

import pytest
import tempfile
import shutil
from pathlib import Path

from homunculus.config import (
    HomunculusConfig,
    load_config,
    save_config,
    get_archetype_config_path,
    merge_archetype_config,
)
from homunculus.models.base import Archetype, Gender


# =============================================================================
# FIXTURES
# =============================================================================

@pytest.fixture
def temp_config_dir():
    """Create a temporary directory for test config files."""
    dirpath = tempfile.mkdtemp()
    yield dirpath
    shutil.rmtree(dirpath)


# =============================================================================
# CONFIG PATH TESTS
# =============================================================================

class TestConfigPaths:
    """Test configuration path resolution."""

    def test_archetype_path_exists(self):
        """Test archetype config paths are resolvable."""
        for archetype in Archetype:
            path = get_archetype_config_path(archetype)
            # Path should be a valid path object (may or may not exist in tests)
            assert path is not None


# =============================================================================
# CONFIG LOADING TESTS
# =============================================================================

class TestConfigLoading:
    """Test configuration loading."""

    def test_load_default_config(self):
        """Test loading the default configuration."""
        # This test depends on the actual config files existing
        # In a real test environment, we'd mock these
        try:
            config = load_config()
            assert config is not None
            assert config.genesis is not None
            assert config.temperament is not None
        except FileNotFoundError:
            pytest.skip("Default config files not found in test environment")

    def test_config_has_all_sections(self):
        """Test loaded config has all required sections."""
        try:
            config = load_config()
            assert hasattr(config, "genesis")
            assert hasattr(config, "temperament")
            assert hasattr(config, "humors")
            assert hasattr(config, "drives")
            assert hasattr(config, "consciousness")
            assert hasattr(config, "inner_life")
            assert hasattr(config, "circadian")
            assert hasattr(config, "astrology")
            assert hasattr(config, "persistence")
        except FileNotFoundError:
            pytest.skip("Default config files not found in test environment")


# =============================================================================
# CONFIG MODEL TESTS
# =============================================================================

class TestHomunculusConfig:
    """Test HomunculusConfig model."""

    def test_config_model_validation(self):
        """Test config model accepts valid data."""
        # Minimal config for testing
        config_data = {
            "genesis": {
                "name": "TestBot",
                "birth_datetime": "2025-01-15T14:32:00Z",
                "gender": "non_binary",
                "archetype": "sage",
            },
            "temperament": {
                "big_five": {
                    "openness": 0.75,
                    "conscientiousness": 0.60,
                    "extraversion": 0.45,
                    "agreeableness": 0.70,
                    "neuroticism": 0.35,
                },
                "style": {
                    "formality": 0.40,
                    "verbosity": 0.55,
                    "humor": 0.50,
                    "directness": 0.60,
                    "abstraction": 0.65,
                },
                "sensitivities": {
                    "empathy": 0.70,
                    "praise": 0.60,
                    "criticism": 0.40,
                    "novelty": 0.75,
                    "conflict": 0.35,
                },
                "values": ["wisdom", "honesty"],
            },
            "humors": {
                "initial_levels": {
                    "sanguine": 0.50,
                    "choleric": 0.35,
                    "melancholic": 0.40,
                    "phlegmatic": 0.50,
                },
            },
            "drives": {
                "thresholds": {
                    "novelty": 0.60,
                    "connection": 0.55,
                    "expression": 0.65,
                    "resolution": 0.50,
                    "action": 0.70,
                    "rest": 0.60,
                },
            },
        }

        # This should not raise
        config = HomunculusConfig.model_validate(config_data)
        assert config.genesis.name == "TestBot"


# =============================================================================
# ARCHETYPE MERGE TESTS
# =============================================================================

class TestArchetypeMerge:
    """Test archetype configuration merging."""

    def test_merge_archetype_modifies_temperament(self):
        """Test archetype config modifies base temperament."""
        base_config = {
            "temperament": {
                "big_five": {
                    "openness": 0.50,
                    "conscientiousness": 0.50,
                    "extraversion": 0.50,
                    "agreeableness": 0.50,
                    "neuroticism": 0.50,
                },
            },
        }

        archetype_config = {
            "temperament": {
                "big_five": {
                    "openness": 0.85,  # Sage is more open
                },
            },
        }

        merged = merge_archetype_config(base_config, archetype_config)

        # Archetype value should override base
        assert merged["temperament"]["big_five"]["openness"] == 0.85
        # Other values should be preserved from base
        assert merged["temperament"]["big_five"]["conscientiousness"] == 0.50


# =============================================================================
# CONFIG SAVE TESTS
# =============================================================================

class TestConfigSave:
    """Test configuration saving."""

    def test_save_config_creates_file(self, temp_config_dir):
        """Test saving configuration creates a file."""
        config_data = {
            "genesis": {
                "name": "SaveTest",
                "birth_datetime": "2025-01-15T14:32:00Z",
                "gender": "non_binary",
                "archetype": "sage",
            },
            "temperament": {
                "big_five": {
                    "openness": 0.75,
                    "conscientiousness": 0.60,
                    "extraversion": 0.45,
                    "agreeableness": 0.70,
                    "neuroticism": 0.35,
                },
                "style": {
                    "formality": 0.40,
                    "verbosity": 0.55,
                    "humor": 0.50,
                    "directness": 0.60,
                    "abstraction": 0.65,
                },
                "sensitivities": {
                    "empathy": 0.70,
                    "praise": 0.60,
                    "criticism": 0.40,
                    "novelty": 0.75,
                    "conflict": 0.35,
                },
                "values": ["wisdom"],
            },
            "humors": {
                "initial_levels": {
                    "sanguine": 0.50,
                    "choleric": 0.35,
                    "melancholic": 0.40,
                    "phlegmatic": 0.50,
                },
            },
            "drives": {
                "thresholds": {
                    "novelty": 0.60,
                    "connection": 0.55,
                    "expression": 0.65,
                    "resolution": 0.50,
                    "action": 0.70,
                    "rest": 0.60,
                },
            },
        }

        config = HomunculusConfig.model_validate(config_data)
        output_path = Path(temp_config_dir) / "test_config.yaml"

        save_config(config, str(output_path))

        assert output_path.exists()


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
