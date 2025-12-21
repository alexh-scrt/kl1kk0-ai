"""
=============================================================================
KL1KK0 HOMUNCULUS TEST SUITE
=============================================================================

This package contains all unit and integration tests for the Homunculus
personality engine.

TEST ORGANIZATION:
------------------
- test_models.py: Data model validation tests
- test_astrology.py: Natal chart and celestial calculation tests
- test_modifiers.py: Personality modifier tests
- test_persistence.py: State serialization tests
- test_config.py: Configuration loading tests

RUNNING TESTS:
--------------
```bash
# Run all tests
pytest tests/

# Run with coverage
pytest tests/ --cov=src/homunculus

# Run specific test file
pytest tests/test_models.py -v
```

=============================================================================
"""
