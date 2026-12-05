import pytest
from billing import calculate_refund


def test_refund_when_advance_exceeds_services():
    assert calculate_refund(5000, 3000) == 2000


def test_no_refund_when_equal():
    assert calculate_refund(3000, 3000) == 0


def test_no_refund_when_services_exceed_advance():
    assert calculate_refund(1000, 3000) == 0


def test_zero_services_full_refund():
    assert calculate_refund(2500, 0) == 2500


def test_zero_advance():
    assert calculate_refund(0, 100) == 0


def test_float_values_rounded():
    assert calculate_refund(100.75, 50.5) == 50.25


def test_negative_advance_returns_none():
    assert calculate_refund(-100, 50) is None


def test_negative_services_returns_none():
    assert calculate_refund(100, -50) is None


def test_both_zero():
    assert calculate_refund(0, 0) == 0


def test_string_input_raises_type_error():
    with pytest.raises(TypeError):
        calculate_refund("100", 50)


def test_none_input_raises_type_error():
    with pytest.raises(TypeError):
        calculate_refund(None, 50)
