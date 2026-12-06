from grades import is_on_probation
import pytest


def test_is_on_probation_below_threshold():
    """Test CGPA strictly below 2.0 returns True (on probation)."""
    assert is_on_probation(1.5) is True
    assert is_on_probation(0.0) is True
    assert is_on_probation(1.99) is True


def test_is_on_probation_at_threshold():
    """Test CGPA exactly at 2.0 returns False (not on probation)."""
    assert is_on_probation(2.0) is False


def test_is_on_probation_above_threshold():
    """Test CGPA strictly above 2.0 returns False (not on probation)."""
    assert is_on_probation(2.01) is False
    assert is_on_probation(3.5) is False
    assert is_on_probation(4.0) is False


def test_is_on_probation_edge_negative():
    """Test edge case with negative CGPA returns True."""
    assert is_on_probation(-0.5) is True


def test_is_on_probation_invalid_types():
    """Test invalid input types raise appropriate exceptions (TypeError)."""
    with pytest.raises(TypeError):
        is_on_probation("2.0")  # type: ignore

    with pytest.raises(TypeError):
        is_on_probation(None)  # type: ignore

    with pytest.raises(TypeError):
        is_on_probation([1.5])  # type: ignore
