import pytest
from safety import is_driver_safe_to_operate


def test_score_well_above_minimum():
    """Test when the safety score is significantly higher than the default threshold."""
    assert is_driver_safe_to_operate(85) is True


def test_score_equal_to_default_minimum():
    """Test when the safety score is exactly equal to the default minimum threshold (70)."""
    assert is_driver_safe_to_operate(70) is True


def test_score_below_default_minimum():
    """Test when the safety score is below the default minimum threshold."""
    assert is_driver_safe_to_operate(69) is False


def test_score_well_below_minimum():
    """Test when the safety score is significantly lower than the default threshold."""
    assert is_driver_safe_to_operate(40) is False


def test_custom_min_score_passing():
    """Test with a custom minimum threshold where the score meets or exceeds it."""
    assert is_driver_safe_to_operate(80, min_score=75) is True
    assert is_driver_safe_to_operate(75, min_score=75) is True


def test_custom_min_score_failing():
    """Test with a custom minimum threshold where the score is below it."""
    assert is_driver_safe_to_operate(74, min_score=75) is False


def test_edge_case_zero_scores():
    """Test with zero values for score and threshold."""
    assert is_driver_safe_to_operate(0, min_score=0) is True
    assert is_driver_safe_to_operate(0, min_score=10) is False


def test_negative_scores():
    """Test with negative safety scores (edge/invalid-like numerical inputs)."""
    assert is_driver_safe_to_operate(-5, min_score=0) is False
    assert is_driver_safe_to_operate(-5, min_score=-10) is True


def test_floating_point_scores():
    """Test with floating-point safety scores and thresholds."""
    assert is_driver_safe_to_operate(70.5, min_score=70.0) is True
    assert is_driver_safe_to_operate(69.9, min_score=70.0) is False


def test_invalid_types_raise_exception():
    """Test that invalid types for safety_score or min_score raise a TypeError."""
    with pytest.raises(TypeError):
        is_driver_safe_to_operate("70")  # type: ignore

    with pytest.raises(TypeError):
        is_driver_safe_to_operate(70, min_score="70")  # type: ignore

    with pytest.raises(TypeError):
        is_driver_safe_to_operate(None)  # type: ignore
