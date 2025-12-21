"""
KL1KK0 Homunculus Configuration System
======================================

This module handles loading, validating, and managing configuration for
the Homunculus system. Configuration comes from YAML files and is validated
using Pydantic models.

Configuration Hierarchy:
------------------------
Configuration is built in layers:

1. **Defaults**: Built-in sensible defaults in model definitions
2. **Base Config**: default_config.yaml - main configuration file
3. **Archetype Config**: archetypes/{archetype}.yaml - archetype-specific settings
4. **Runtime Overrides**: Dashboard changes, saved to state

Each layer overrides the previous, allowing customization at any level.

File Structure:
---------------
config/
├── default_config.yaml      # Main configuration
├── archetypes/
│   ├── sage.yaml           # Sage archetype defaults
│   ├── caregiver.yaml      # Caregiver archetype defaults
│   └── ...                 # Other archetypes
└── test_config.yaml        # Test configuration

Loading Process:
----------------
1. Load default_config.yaml
2. Validate against HomunculusConfig schema
3. If genesis.archetype specified, load archetype YAML
4. Merge archetype defaults (archetype values override defaults)
5. Return validated HomunculusConfig

Usage:
------
    from homunculus.config import load_config, HomunculusConfig

    # Load from default location
    config = load_config()

    # Load from specific path
    config = load_config("path/to/config.yaml")

    # Access configuration
    print(config.genesis.archetype)
    print(config.temperament.big_five.openness)
"""

from pathlib import Path
from typing import Optional, Any
import yaml

from pydantic import BaseModel, Field, ConfigDict

from homunculus.models.base import Gender, Archetype
from homunculus.models.temperament import BigFive, StyleParams, Sensitivities
from homunculus.models.humors import HumorParams
from homunculus.models.drives import DriveParams
from homunculus.models.consciousness import ConsciousnessConfig
from homunculus.models.inner_life import InnerLifeConfig


# =============================================================================
# CONFIGURATION MODELS
# =============================================================================

class GenesisConfig(BaseModel):
    """
    Configuration for the Genesis layer.

    These are the initial identity settings. Note that actual Genesis
    objects are immutable once created - this config just provides
    the initial values.

    Attributes:
    -----------
    name : str
        Name of the Homunculus

    birth_datetime : str
        ISO format datetime string for birth

    birth_location : tuple[float, float] | None
        Optional (lat, lon) for birth location

    gender : Gender
        Gender identity

    archetype : Archetype
        Personality archetype
    """

    model_config = ConfigDict(validate_assignment=True)

    name: str = Field(
        default="KL1KK0",
        description="Name of the Homunculus."
    )

    birth_datetime: str = Field(
        default="2025-01-15T14:32:00Z",
        description="ISO format datetime for birth."
    )

    birth_location: Optional[tuple[float, float]] = Field(
        default=None,
        description="(lat, lon) for birth location."
    )

    gender: Gender = Field(
        default=Gender.NON_BINARY,
        description="Gender identity."
    )

    archetype: Archetype = Field(
        default=Archetype.SAGE,
        description="Personality archetype."
    )


class TemperamentConfig(BaseModel):
    """
    Configuration for the Temperament layer.

    These are the stable personality traits that can be adjusted
    via the dashboard.

    Attributes:
    -----------
    big_five : BigFive
        The OCEAN personality dimensions

    style : StyleParams
        Communication style parameters

    sensitivities : Sensitivities
        Emotional reaction sensitivities

    values : list[str]
        Ordered list of guiding values
    """

    model_config = ConfigDict(validate_assignment=True)

    big_five: BigFive = Field(
        default_factory=BigFive,
        description="Big Five personality dimensions."
    )

    style: StyleParams = Field(
        default_factory=StyleParams,
        description="Communication style parameters."
    )

    sensitivities: Sensitivities = Field(
        default_factory=Sensitivities,
        description="Emotional reaction sensitivities."
    )

    values: list[str] = Field(
        default_factory=lambda: ["wisdom", "honesty", "curiosity", "kindness", "growth"],
        description="Ordered list of guiding values."
    )


class CircadianConfig(BaseModel):
    """
    Configuration for circadian rhythm.

    Controls time-of-day energy variations.

    Attributes:
    -----------
    timezone : str
        Timezone for circadian calculations

    energy_curve : dict[str, float]
        Energy multiplier by hour (00-23)
    """

    model_config = ConfigDict(validate_assignment=True)

    timezone: str = Field(
        default="UTC",
        description="Timezone for circadian calculations."
    )

    energy_curve: dict[str, float] = Field(
        default_factory=lambda: {
            "00": 0.3, "02": 0.2, "04": 0.2, "06": 0.5,
            "08": 0.8, "10": 1.0, "12": 0.9, "14": 0.85,
            "16": 0.95, "18": 0.9, "20": 0.7, "22": 0.5,
        },
        description="Energy multiplier by hour."
    )


class MoonPhaseConfig(BaseModel):
    """Configuration for moon phase effects."""

    model_config = ConfigDict(validate_assignment=True)

    enabled: bool = Field(default=True)
    emotional_amplitude: float = Field(default=0.15, ge=0.0, le=0.5)


class MercuryRetrogradeConfig(BaseModel):
    """Configuration for mercury retrograde effects."""

    model_config = ConfigDict(validate_assignment=True)

    enabled: bool = Field(default=True)
    communication_penalty: float = Field(default=0.1, ge=0.0, le=0.3)


class CycleEffectsConfig(BaseModel):
    """Configuration for general astrological cycle effects."""

    model_config = ConfigDict(validate_assignment=True)

    enabled: bool = Field(default=True)
    max_effect: float = Field(default=0.1, ge=0.0, le=0.3)


class AstrologyConfig(BaseModel):
    """
    Configuration for astrological modulation.

    Controls how astrological cycles affect mood baselines.

    Attributes:
    -----------
    enabled : bool
        Whether astrology is enabled

    moon_phase : MoonPhaseConfig
        Moon phase effect settings

    mercury_retrograde : MercuryRetrogradeConfig
        Mercury retrograde effect settings

    cycle_effects : CycleEffectsConfig
        General cycle effect settings
    """

    model_config = ConfigDict(validate_assignment=True)

    enabled: bool = Field(
        default=True,
        description="Whether astrological modulation is enabled."
    )

    moon_phase: MoonPhaseConfig = Field(
        default_factory=MoonPhaseConfig,
        description="Moon phase effect settings."
    )

    mercury_retrograde: MercuryRetrogradeConfig = Field(
        default_factory=MercuryRetrogradeConfig,
        description="Mercury retrograde effect settings."
    )

    cycle_effects: CycleEffectsConfig = Field(
        default_factory=CycleEffectsConfig,
        description="General cycle effect settings."
    )


class PersistenceConfig(BaseModel):
    """
    Configuration for state persistence.

    Controls how and when state is saved.

    Attributes:
    -----------
    auto_save_interval_seconds : int
        How often to auto-save state

    state_file : str
        Path to state file

    config_file : str
        Path to config file

    event_log_max_size : int
        Maximum events to keep

    humor_history_max_hours : int
        Hours of humor history to keep
    """

    model_config = ConfigDict(validate_assignment=True)

    auto_save_interval_seconds: int = Field(
        default=300,
        ge=60,
        description="How often to auto-save state (seconds)."
    )

    state_file: str = Field(
        default="homunculus_state.json",
        description="Path to state file."
    )

    config_file: str = Field(
        default="homunculus_config.yaml",
        description="Path to config file."
    )

    event_log_max_size: int = Field(
        default=10000,
        ge=100,
        description="Maximum events to keep."
    )

    humor_history_max_hours: int = Field(
        default=168,
        ge=1,
        description="Hours of humor history to keep."
    )


class HomunculusConfig(BaseModel):
    """
    Complete configuration for the Homunculus system.

    This is the top-level configuration object that contains all
    settings for initializing and running the Homunculus.

    Attributes:
    -----------
    genesis : GenesisConfig
        Identity and birth configuration

    temperament : TemperamentConfig
        Stable personality configuration

    humors : HumorParams
        Humor dynamics configuration

    drives : DriveParams
        Drive dynamics configuration

    consciousness : ConsciousnessConfig
        Consciousness and timing configuration

    inner_life : InnerLifeConfig
        Inner dialog and dreams configuration

    circadian : CircadianConfig
        Circadian rhythm configuration

    astrology : AstrologyConfig
        Astrological modulation configuration

    persistence : PersistenceConfig
        State persistence configuration
    """

    model_config = ConfigDict(validate_assignment=True)

    genesis: GenesisConfig = Field(
        default_factory=GenesisConfig,
        description="Identity and birth configuration."
    )

    temperament: TemperamentConfig = Field(
        default_factory=TemperamentConfig,
        description="Stable personality configuration."
    )

    humors: HumorParams = Field(
        default_factory=HumorParams,
        description="Humor dynamics configuration."
    )

    drives: DriveParams = Field(
        default_factory=DriveParams,
        description="Drive dynamics configuration."
    )

    consciousness: ConsciousnessConfig = Field(
        default_factory=ConsciousnessConfig,
        description="Consciousness and timing configuration."
    )

    inner_life: InnerLifeConfig = Field(
        default_factory=InnerLifeConfig,
        description="Inner dialog and dreams configuration."
    )

    circadian: CircadianConfig = Field(
        default_factory=CircadianConfig,
        description="Circadian rhythm configuration."
    )

    astrology: AstrologyConfig = Field(
        default_factory=AstrologyConfig,
        description="Astrological modulation configuration."
    )

    persistence: PersistenceConfig = Field(
        default_factory=PersistenceConfig,
        description="State persistence configuration."
    )


# =============================================================================
# CONFIGURATION LOADING FUNCTIONS
# =============================================================================

def _deep_merge(base: dict, override: dict) -> dict:
    """
    Deep merge two dictionaries.

    Override values take precedence. Nested dicts are merged recursively.
    Lists are replaced, not merged.

    Parameters:
    -----------
    base : dict
        Base dictionary

    override : dict
        Override dictionary (values take precedence)

    Returns:
    --------
    dict
        Merged dictionary
    """
    result = base.copy()

    for key, value in override.items():
        if key in result and isinstance(result[key], dict) and isinstance(value, dict):
            result[key] = _deep_merge(result[key], value)
        else:
            result[key] = value

    return result


def load_yaml_file(path: Path) -> dict:
    """
    Load a YAML file and return as dictionary.

    Parameters:
    -----------
    path : Path
        Path to YAML file

    Returns:
    --------
    dict
        Parsed YAML contents

    Raises:
    -------
    FileNotFoundError
        If file doesn't exist

    yaml.YAMLError
        If YAML is invalid
    """
    with open(path, 'r') as f:
        return yaml.safe_load(f) or {}


def load_archetype_config(archetype: Archetype, config_dir: Path) -> dict:
    """
    Load archetype-specific configuration.

    Parameters:
    -----------
    archetype : Archetype
        The archetype to load

    config_dir : Path
        Path to config directory

    Returns:
    --------
    dict
        Archetype configuration, or empty dict if not found
    """
    archetype_path = config_dir / "archetypes" / f"{archetype.value}.yaml"

    if archetype_path.exists():
        return load_yaml_file(archetype_path)
    return {}


def load_config(
    config_path: Optional[str] = None,
    apply_archetype: bool = True
) -> HomunculusConfig:
    """
    Load and validate Homunculus configuration.

    This is the main entry point for configuration loading.

    Parameters:
    -----------
    config_path : str | None
        Path to configuration file. If None, uses default location.

    apply_archetype : bool
        Whether to load and merge archetype-specific settings.

    Returns:
    --------
    HomunculusConfig
        Validated configuration object

    Raises:
    -------
    FileNotFoundError
        If config file doesn't exist

    pydantic.ValidationError
        If configuration is invalid

    Example:
    --------
        config = load_config()
        print(config.genesis.name)
        print(config.temperament.big_five.openness)
    """
    # Determine config path
    if config_path is None:
        # Try common locations
        possible_paths = [
            Path("src/config/default_config.yaml"),
            Path("config/default_config.yaml"),
            Path(__file__).parent.parent / "config" / "default_config.yaml",
        ]
        for path in possible_paths:
            if path.exists():
                config_path = str(path)
                break

    if config_path is None:
        # No config found, use defaults
        return HomunculusConfig()

    config_file = Path(config_path)
    config_dir = config_file.parent

    # Load base configuration
    config_data = load_yaml_file(config_file)

    # Load and merge archetype configuration if specified
    if apply_archetype and "genesis" in config_data:
        archetype_str = config_data.get("genesis", {}).get("archetype")
        if archetype_str:
            try:
                archetype = Archetype(archetype_str)
                archetype_config = load_archetype_config(archetype, config_dir)
                if archetype_config:
                    config_data = _deep_merge(archetype_config, config_data)
            except ValueError:
                pass  # Invalid archetype, ignore

    # Validate and return
    return HomunculusConfig(**config_data)


def save_config(config: HomunculusConfig, path: str) -> None:
    """
    Save configuration to YAML file.

    Parameters:
    -----------
    config : HomunculusConfig
        Configuration to save

    path : str
        Path to save to
    """
    config_dict = config.model_dump()

    with open(path, 'w') as f:
        yaml.safe_dump(config_dict, f, default_flow_style=False, sort_keys=False)


def get_default_config() -> HomunculusConfig:
    """
    Get the default configuration with all defaults applied.

    Returns:
    --------
    HomunculusConfig
        Default configuration
    """
    return HomunculusConfig()
