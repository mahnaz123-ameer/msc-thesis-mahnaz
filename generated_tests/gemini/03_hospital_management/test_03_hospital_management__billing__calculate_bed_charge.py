import pytest
from billing import calculate_bed_charge

@pytest.mark.parametrize(
    "ward_type, days, expected",
    [
        ("general", 5, 5000),
        ("semi_private", 3, 7500),
        ("private", 2, 10000),
        ("icu", 1, 15000),
        ("nicu", 4, 80000),
    ]
)
def test_calculate_bed_charge_normal(ward_type, days, expected):
    """Test normal calculation cases for various valid ward types and positive days."""
    assert calculate_bed_charge(ward_type, days) == expected

def test_calculate_bed_charge_zero_days():
    """Test calculation when the number of days is zero."""
    assert calculate_bed_charge("general", 0) == 0
    assert calculate_bed_charge("icu", 0) == 0

def test_calculate_bed_charge_negative_days():
    """Test that negative days return None."""
    assert calculate_bed_charge("general", -1) is None
    assert calculate_bed_charge("icu", -10) is None

def test_calculate_bed_charge_invalid_ward():
    """Test that an invalid ward type returns None."""
    assert calculate_bed_charge("luxury", 5) is None
    assert calculate_bed_charge("", 3) is None
    assert calculate_bed_charge("GENERAL", 2) is None  # Case sensitivity check

def test_calculate_bed_charge_invalid_types():
    """Test behavior with unexpected input types for days or ward_type if applicable."""
    # Assuming standard type expectations based on implementation
    assert calculate_bed_charge("general", -5) is None
