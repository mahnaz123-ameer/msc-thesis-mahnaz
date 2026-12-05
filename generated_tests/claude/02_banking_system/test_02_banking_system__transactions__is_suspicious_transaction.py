import pytest

from transactions import is_suspicious_transaction


def test_normal_amount_not_suspicious():
    assert is_suspicious_transaction(500, 1000) is False


def test_large_amount_suspicious():
    assert is_suspicious_transaction(20000, 1000) is True


def test_exactly_threshold_not_suspicious():
    assert is_suspicious_transaction(10000, 1000) is False


def test_just_above_threshold_suspicious():
    assert is_suspicious_transaction(10000.01, 1000) is True


def test_custom_multiplier():
    assert is_suspicious_transaction(3001, 1000, threshold_multiplier=3) is True
    assert is_suspicious_transaction(3000, 1000, threshold_multiplier=3) is False


def test_multiplier_zero_any_positive_is_suspicious():
    assert is_suspicious_transaction(1, 1000, threshold_multiplier=0) is True


def test_zero_amount_not_suspicious():
    assert is_suspicious_transaction(0, 100) is False


def test_negative_amount_not_suspicious():
    assert is_suspicious_transaction(-50000, 100) is False


def test_zero_average_returns_false():
    assert is_suspicious_transaction(1_000_000, 0) is False


def test_negative_average_returns_false():
    assert is_suspicious_transaction(1_000_000, -10) is False


def test_float_average():
    assert is_suspicious_transaction(26, 2.5) is True


def test_none_amount_raises_type_error():
    with pytest.raises(TypeError):
        is_suspicious_transaction(None, 100)


def test_none_average_raises_type_error():
    with pytest.raises(TypeError):
        is_suspicious_transaction(100, None)


def test_string_amount_raises_type_error():
    with pytest.raises(TypeError):
        is_suspicious_transaction("5000", 100)
