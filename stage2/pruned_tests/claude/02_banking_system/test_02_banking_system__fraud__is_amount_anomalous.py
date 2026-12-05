import pytest

from fraud import is_amount_anomalous


def test_normal_amount_not_anomalous():
    assert is_amount_anomalous(1000, 1000) is False


def test_high_amount_anomalous():
    assert is_amount_anomalous(6000, 1000) is True


def test_exactly_at_threshold_not_anomalous():
    assert is_amount_anomalous(5000, 1000) is False


def test_just_above_threshold_anomalous():
    assert is_amount_anomalous(5000.01, 1000) is True


def test_custom_multiplier():
    assert is_amount_anomalous(2500, 1000, multiplier=2) is True
    assert is_amount_anomalous(1500, 1000, multiplier=2) is False


def test_multiplier_one():
    assert is_amount_anomalous(101, 100, multiplier=1) is True
    assert is_amount_anomalous(100, 100, multiplier=1) is False


def test_zero_amount_not_anomalous():
    assert is_amount_anomalous(0, 100) is False


def test_negative_amount_not_anomalous():
    assert is_amount_anomalous(-1000, 100) is False


def test_zero_average_returns_false():
    assert is_amount_anomalous(1_000_000, 0) is False


def test_negative_average_returns_false():
    assert is_amount_anomalous(1_000_000, -50) is False


def test_float_values():
    assert is_amount_anomalous(10.6, 2.1) is True


def test_none_amount_raises_type_error():
    with pytest.raises(TypeError):
        is_amount_anomalous(None, 100)


def test_none_average_raises_type_error():
    with pytest.raises(TypeError):
        is_amount_anomalous(100, None)


def test_string_amount_raises_type_error():
    with pytest.raises(TypeError):
        is_amount_anomalous("6000", 1000)
