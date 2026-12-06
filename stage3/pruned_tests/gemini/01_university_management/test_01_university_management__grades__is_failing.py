from grades import is_failing
import pytest


def test_is_failing_normal_passing():
    assert is_failing(40) is False
    assert is_failing(50) is False
    assert is_failing(100) is False


def test_is_failing_normal_failing():
    assert is_failing(39) is True
    assert is_failing(0) is True
    assert is_failing(25.5) is True


def test_is_failing_edge_cases():
    # Exactly at the threshold
    assert is_failing(39.99) is True
    assert is_failing(40.0) is False
    # Negative marks
    assert is_failing(-1) is True


def test_is_failing_none():
    assert is_failing(None) is True


def test_is_failing_invalid_types():
    with pytest.raises(TypeError):
        is_failing("40")

    with pytest.raises(TypeError):
        is_failing([35])
