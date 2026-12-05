import pytest
from fees import calculate_refund


def test_no_weeks_completed_capped_at_75_percent():
    assert calculate_refund(10000, 0, 10) == 7500


def test_half_completed():
    assert calculate_refund(10000, 5, 10) == 5000


def test_quarter_completed_exactly_75_percent():
    assert calculate_refund(10000, 1, 4) == 7500


def test_small_fraction_completed_capped():
    assert calculate_refund(10000, 1, 10) == 7500


def test_three_quarters_completed():
    assert calculate_refund(10000, 3, 4) == 2500


def test_all_weeks_completed_returns_zero():
    assert calculate_refund(10000, 10, 10) == 0


def test_more_weeks_than_total_returns_zero():
    assert calculate_refund(10000, 12, 10) == 0


def test_rounding_to_two_decimals():
    assert calculate_refund(100, 2, 3) == pytest.approx(33.33)


def test_zero_paid_amount():
    assert calculate_refund(0, 2, 10) == 0


def test_negative_paid_amount_returns_none():
    assert calculate_refund(-1, 2, 10) is None


def test_negative_completed_weeks_returns_none():
    assert calculate_refund(1000, -1, 10) is None


def test_zero_total_weeks_returns_none():
    assert calculate_refund(1000, 0, 0) is None


def test_negative_total_weeks_returns_none():
    assert calculate_refund(1000, 1, -5) is None


def test_float_weeks():
    assert calculate_refund(1000, 2.5, 5) == 500


def test_never_exceeds_75_percent():
    for paid in (100, 999.99, 123456):
        assert calculate_refund(paid, 0, 20) <= round(paid * 0.75, 2)


def test_none_paid_raises_type_error():
    with pytest.raises(TypeError):
        calculate_refund(None, 1, 10)


def test_string_total_weeks_raises_type_error():
    with pytest.raises(TypeError):
        calculate_refund(1000, 1, "10")
