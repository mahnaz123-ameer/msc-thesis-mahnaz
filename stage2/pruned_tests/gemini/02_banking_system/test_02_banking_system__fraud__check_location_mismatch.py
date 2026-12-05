import pytest
from fraud import check_location_mismatch


def test_matching_locations():
    """Test when the current country matches the last known country."""
    assert check_location_mismatch("USA", "USA") is False


def test_mismatching_locations():
    """Test when the current country does not match the last known country."""
    assert check_location_mismatch("USA", "Canada") is True


def test_case_sensitivity():
    """Test that country comparisons are case-sensitive."""
    assert check_location_mismatch("usa", "USA") is True


def test_empty_string_inputs():
    """Test handling of empty string inputs."""
    assert check_location_mismatch("", "") is False
    assert check_location_mismatch("USA", "") is True
    assert check_location_mismatch("", "USA") is True


def test_none_inputs():
    """Test handling of None inputs."""
    assert check_location_mismatch(None, None) is False
    assert check_location_mismatch("USA", None) is True
    assert check_location_mismatch(None, "USA") is True


def test_mixed_type_inputs():
    """Test handling of unexpected types like integers or booleans."""
    assert check_location_mismatch(123, 123) is False
    assert check_location_mismatch(123, 456) is True
    assert check_location_mismatch("USA", 123) is True
