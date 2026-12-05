import pytest
from fare import is_surge_active


def test_surge_above_default_threshold():
    assert is_surge_active(1.5) is True


def test_surge_at_default_threshold():
    assert is_surge_active(1.2) is True


def test_surge_just_below_default_threshold():
    assert is_surge_active(1.19) is False


def test_no_surge_multiplier_one():
    assert is_surge_active(1.0) is False


def test_surge_large_multiplier():
    assert is_surge_active(5) is True


def test_custom_threshold_active():
    assert is_surge_active(1.6, threshold=1.5) is True


def test_custom_threshold_inactive():
    assert is_surge_active(1.4, threshold=1.5) is False


def test_custom_threshold_equal():
    assert is_surge_active(2, threshold=2) is True


def test_zero_multiplier():
    assert is_surge_active(0) is False


def test_negative_multiplier():
    assert is_surge_active(-1.5) is False


def test_integer_multiplier():
    assert is_surge_active(2) is True


def test_none_multiplier_raises_type_error():
    with pytest.raises(TypeError):
        is_surge_active(None)


def test_string_multiplier_raises_type_error():
    with pytest.raises(TypeError):
        is_surge_active("1.5")


def test_none_threshold_raises_type_error():
    with pytest.raises(TypeError):
        is_surge_active(1.5, threshold=None)
