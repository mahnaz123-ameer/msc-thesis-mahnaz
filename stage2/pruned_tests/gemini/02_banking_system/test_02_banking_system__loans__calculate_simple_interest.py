import pytest
from loans import calculate_simple_interest


def test_calculate_simple_interest_normal():
    # 1000 principal, 5% rate, 2 years -> 1000 * 0.05 * 2 = 100.0
    assert calculate_simple_interest(1000, 5, 2) == 100.0


def test_calculate_simple_interest_decimal_rounding():
    # 1234.56 principal, 7.5% rate, 3 years -> 1234.56 * 0.075 * 3 = 277.776 -> rounds to 277.78
    assert calculate_simple_interest(1234.56, 7.5, 3) == 277.78


def test_calculate_simple_interest_floats():
    assert calculate_simple_interest(100.5, 2.5, 1.5) == 3.77


@pytest.mark.parametrize(
    "principal, rate, years",
    [
        (0, 5, 2),       # Principal is zero
        (-1000, 5, 2),   # Principal is negative
        (1000, 0, 2),    # Rate is zero
        (1000, -5, 2),   # Rate is negative
        (1000, 5, 0),    # Years is zero
        (1000, 5, -2),   # Years is negative
        (0, 0, 0),       # All zero
        (-100, -5, -1),  # All negative
    ],
)
def test_calculate_simple_interest_invalid_inputs(principal, rate, years):
    assert calculate_simple_interest(principal, rate, years) is None
