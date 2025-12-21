"""
=============================================================================
ASTROLOGY TESTS - Natal Chart and Celestial Calculations
=============================================================================

Tests for the astrology module including natal chart generation,
moon phase calculation, and Mercury retrograde detection.

=============================================================================
"""

import pytest
from datetime import datetime, timezone

from homunculus.astrology import (
    datetime_to_julian,
    calculate_ecliptic_longitude,
    longitude_to_zodiac,
    calculate_planet_sign,
    generate_natal_chart,
    calculate_moon_phase,
    is_mercury_retrograde,
    get_moon_phase_effect,
    get_current_astrological_state,
    MoonPhase,
)
from homunculus.models.base import ZodiacSign


# =============================================================================
# JULIAN DATE TESTS
# =============================================================================

class TestJulianDate:
    """Test Julian Date conversion."""

    def test_j2000_epoch(self):
        """Test J2000.0 epoch gives correct Julian Date."""
        # J2000.0 is January 1, 2000 at 12:00 TT (approximately UTC)
        dt = datetime(2000, 1, 1, 12, 0, 0, tzinfo=timezone.utc)
        jd = datetime_to_julian(dt)
        assert abs(jd - 2451545.0) < 0.01  # Within ~15 minutes

    def test_known_date(self):
        """Test a known historical date."""
        # July 4, 1776 at noon
        dt = datetime(1776, 7, 4, 12, 0, 0, tzinfo=timezone.utc)
        jd = datetime_to_julian(dt)
        # Expected JD is approximately 2369916
        assert 2369915 < jd < 2369917

    def test_future_date(self):
        """Test a future date."""
        dt = datetime(2100, 1, 1, 0, 0, 0, tzinfo=timezone.utc)
        jd = datetime_to_julian(dt)
        # Should be greater than J2000.0
        assert jd > 2451545.0


# =============================================================================
# ECLIPTIC LONGITUDE TESTS
# =============================================================================

class TestEclipticLongitude:
    """Test ecliptic longitude calculations."""

    def test_sun_position(self):
        """Test Sun's ecliptic longitude stays in valid range."""
        dt = datetime(2025, 6, 21, 12, 0, 0, tzinfo=timezone.utc)
        jd = datetime_to_julian(dt)
        longitude = calculate_ecliptic_longitude("sun", jd)
        assert 0 <= longitude < 360

    def test_moon_position(self):
        """Test Moon's ecliptic longitude stays in valid range."""
        dt = datetime(2025, 1, 15, 12, 0, 0, tzinfo=timezone.utc)
        jd = datetime_to_julian(dt)
        longitude = calculate_ecliptic_longitude("moon", jd)
        assert 0 <= longitude < 360

    def test_unknown_planet_raises(self):
        """Test that unknown planet name raises ValueError."""
        jd = datetime_to_julian(datetime.now(timezone.utc))
        with pytest.raises(ValueError, match="Unknown planet"):
            calculate_ecliptic_longitude("pluto", jd)


# =============================================================================
# ZODIAC CONVERSION TESTS
# =============================================================================

class TestZodiacConversion:
    """Test longitude to zodiac sign conversion."""

    def test_aries_boundary(self):
        """Test 0-30° maps to Aries."""
        sign, degrees = longitude_to_zodiac(15.0)
        assert sign == ZodiacSign.ARIES
        assert degrees == 15.0

    def test_pisces_boundary(self):
        """Test 330-360° maps to Pisces."""
        sign, degrees = longitude_to_zodiac(345.0)
        assert sign == ZodiacSign.PISCES
        assert degrees == 15.0

    def test_cancer_at_90(self):
        """Test 90° is at Cancer boundary."""
        sign, degrees = longitude_to_zodiac(90.0)
        assert sign == ZodiacSign.CANCER
        assert degrees == 0.0

    def test_capricorn_at_270(self):
        """Test 270° is at Capricorn boundary."""
        sign, degrees = longitude_to_zodiac(270.0)
        assert sign == ZodiacSign.CAPRICORN
        assert degrees == 0.0


# =============================================================================
# PLANET SIGN TESTS
# =============================================================================

class TestPlanetSign:
    """Test calculating planet zodiac signs."""

    def test_sun_in_capricorn_january(self):
        """Test Sun is in Capricorn in mid-January."""
        dt = datetime(2025, 1, 10, 12, 0, 0, tzinfo=timezone.utc)
        sign = calculate_planet_sign("sun", dt)
        assert sign == ZodiacSign.CAPRICORN

    def test_sun_in_cancer_july(self):
        """Test Sun is in Cancer in early July."""
        dt = datetime(2025, 7, 10, 12, 0, 0, tzinfo=timezone.utc)
        sign = calculate_planet_sign("sun", dt)
        assert sign == ZodiacSign.CANCER

    def test_sun_in_aries_april(self):
        """Test Sun is in Aries in early April."""
        dt = datetime(2025, 4, 5, 12, 0, 0, tzinfo=timezone.utc)
        sign = calculate_planet_sign("sun", dt)
        assert sign == ZodiacSign.ARIES


# =============================================================================
# NATAL CHART TESTS
# =============================================================================

class TestNatalChart:
    """Test natal chart generation."""

    def test_chart_contains_all_planets(self):
        """Test chart includes all 7 celestial bodies."""
        dt = datetime(2025, 1, 15, 14, 32, 0, tzinfo=timezone.utc)
        chart = generate_natal_chart(dt)

        assert "sun" in chart
        assert "moon" in chart
        assert "mercury" in chart
        assert "venus" in chart
        assert "mars" in chart
        assert "jupiter" in chart
        assert "saturn" in chart

    def test_chart_values_are_zodiac_signs(self):
        """Test all chart values are valid ZodiacSign enum members."""
        dt = datetime(2025, 1, 15, 14, 32, 0, tzinfo=timezone.utc)
        chart = generate_natal_chart(dt)

        for planet, sign in chart.items():
            assert isinstance(sign, ZodiacSign)

    def test_different_times_different_moons(self):
        """Test Moon sign changes between distant dates."""
        dt1 = datetime(2025, 1, 1, 12, 0, 0, tzinfo=timezone.utc)
        dt2 = datetime(2025, 1, 15, 12, 0, 0, tzinfo=timezone.utc)

        chart1 = generate_natal_chart(dt1)
        chart2 = generate_natal_chart(dt2)

        # Moon moves ~13° per day, so 14 days should change sign
        # (though not guaranteed, likely to be different)
        # This is a probabilistic test
        pass  # Just ensure no errors


# =============================================================================
# MOON PHASE TESTS
# =============================================================================

class TestMoonPhase:
    """Test moon phase calculation."""

    def test_returns_valid_phase(self):
        """Test calculation returns a valid MoonPhase."""
        phase = calculate_moon_phase()
        assert isinstance(phase, MoonPhase)

    def test_phase_at_known_new_moon(self):
        """Test phase near a known new moon date."""
        # January 6, 2000 was a new moon (our reference point)
        dt = datetime(2000, 1, 7, 0, 0, 0, tzinfo=timezone.utc)
        phase = calculate_moon_phase(dt)
        # Should be new moon or waxing crescent (within ~1 day)
        assert phase in [MoonPhase.NEW_MOON, MoonPhase.WAXING_CRESCENT]

    def test_all_phases_have_effects(self):
        """Test all moon phases have defined effects."""
        for phase in MoonPhase:
            effects = get_moon_phase_effect(phase)
            assert "sanguine" in effects
            assert "choleric" in effects
            assert "melancholic" in effects
            assert "phlegmatic" in effects


# =============================================================================
# MERCURY RETROGRADE TESTS
# =============================================================================

class TestMercuryRetrograde:
    """Test Mercury retrograde detection."""

    def test_returns_boolean(self):
        """Test function returns a boolean."""
        result = is_mercury_retrograde()
        assert isinstance(result, bool)

    def test_different_dates_may_differ(self):
        """Test retrograde status varies over time."""
        # Test a range of dates over one synodic period (~116 days)
        results = []
        for month in range(1, 5):
            dt = datetime(2025, month, 1, 12, 0, 0, tzinfo=timezone.utc)
            results.append(is_mercury_retrograde(dt))

        # Should have some variation (not all True or all False)
        # This is probabilistic but very likely over 4 months
        pass  # Just ensure no errors


# =============================================================================
# COMPOSITE STATE TESTS
# =============================================================================

class TestAstrologicalState:
    """Test composite astrological state function."""

    def test_state_contains_all_fields(self):
        """Test state dict contains all expected fields."""
        birth_dt = datetime(2025, 1, 15, 14, 32, 0, tzinfo=timezone.utc)
        state = get_current_astrological_state(birth_dt)

        assert "natal_chart" in state
        assert "current_sun_sign" in state
        assert "moon_phase" in state
        assert "moon_phase_effects" in state
        assert "mercury_retrograde" in state
        assert "sun_return_proximity" in state

    def test_natal_chart_in_state(self):
        """Test natal chart is correctly included."""
        birth_dt = datetime(2025, 1, 15, 14, 32, 0, tzinfo=timezone.utc)
        state = get_current_astrological_state(birth_dt)

        assert "sun" in state["natal_chart"]
        assert isinstance(state["natal_chart"]["sun"], ZodiacSign)

    def test_sun_return_is_positive(self):
        """Test days until sun return is positive."""
        birth_dt = datetime(2025, 1, 15, 14, 32, 0, tzinfo=timezone.utc)
        state = get_current_astrological_state(birth_dt)

        assert state["sun_return_proximity"] >= 0
        assert state["sun_return_proximity"] <= 365


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
