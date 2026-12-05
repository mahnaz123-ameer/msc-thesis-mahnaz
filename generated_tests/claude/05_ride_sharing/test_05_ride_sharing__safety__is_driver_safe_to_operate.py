import pytest
from safety import is_driver_safe_to_operate


def test_high_score_is_safe():
    assert is_driver_safe_to_operate(95) is True


def test_score_at_default_minimum_is_safe():
    assert is_driver_safe_to_operate(70) is True


def test_score_just_below_default_minimum_is_unsafe():
    assert is_driver_safe_to_operate(69.99) is False


def test_low_score_is_unsafe():
    assert is_driver_safe_to_operate(30) is False


def test_max_score():
    assert is_driver_safe_to_operate(100) is True


def test_zero_score():
    assert is_driver_safe_to_operate(0) is False


def test_custom_min_score():
    assert is_driver_safe_to_operate(80, min_score=85) is False
    assert is_driver_safe_to_operate(85, min_score=85) is True


def test_zero_min_score():
    assert is_driver_safe_to_operate(0, min_score=0) is True


def test_negative_score():
    assert is_driver_safe_to_operate(-10) is False


def test_none_score_raises_type_error():
    with pytest.raises(TypeError):
        is_driver_safe_to_operate(None)


def test_string_score_raises_type_error():
    with pytest.raises(TypeError):
        is_driver_safe_to_operate("80")
