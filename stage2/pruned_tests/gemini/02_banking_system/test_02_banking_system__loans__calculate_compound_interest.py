import pytest
from loans import calculate_compound_interest


def test_calculate_compound_interest_normal():
    # Principal: 1000, Rate: 5%, Years: 2, Compounds: 12 (monthly)
    # r = 5 / 100 / 12 = 0.00416666...
    # n = 12 * 2 = 24
    # amount = 1000 * (1 + 0.00416666...)^24 ≈ 1104.94
    # interest = 1104.94 - 1000 = 104.94
    result = calculate_compound_interest(1000, 5, 2, 12)
    assert result == 104.94


def test_calculate_compound_interest_annual():
    # Principal: 5000, Rate: 10%, Years: 1, Compounds: 1 (annually)
    # Interest = 5000 * (1 + 0.10)^1 - 5000 = 500.00
    result = calculate_compound_interest(5000, 10, 1, 1)
    assert result == 500.00


def test_calculate_compound_interest_default_compounds():
    # Check default compounds_per_year = 12
    result_default = calculate_compound_interest(1000, 5, 1)
    result_explicit = calculate_compound_interest(1000, 5, 1, 12)
    assert result_default == result_explicit


@pytest.mark.parametrize(
    "principal, rate_percent, years, compounds_per_year",
    [
        (0, 5, 1, 12),       # Principal is zero
        (-1000, 5, 1, 12),   # Principal is negative
        (1000, 0, 1, 12),    # Rate is zero
        (1000, -5, 1, 12),   # Rate is negative
        (1000, 5, 0, 12),    # Years is zero
        (1000, 5, -1, 12),   # Years is negative
    ],
)
def test_calculate_compound_interest_invalid_inputs(
    principal, rate_percent, years, compounds_per_year
):
    result = calculate_compound_interest(
        principal, rate_percent, years, compounds_per_year
    )
    assert result is None
