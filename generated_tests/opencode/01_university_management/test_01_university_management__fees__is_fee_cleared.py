import pytest

from fees import is_fee_cleared


def test_exact_payment_clears_fee():
    assert is_fee_cleared(1000.0, 1000.0) is True


def test_overpayment_clears_fee():
    assert is_fee_cleared(1000.0, 1150.0) is True


def test_underpayment_within_default_tolerance_clears_fee():
    assert is_fee_cleared(100.0, 99.99) is True


def test_underpayment_beyond_default_tolerance_does_not_clear_fee():
    assert is_fee_cleared(100.0, 99.98) is False


def test_balance_equal_to_tolerance_clears_fee():
    assert is_fee_cleared(100.0, 99.99, tolerance=0.01) is True


def test_custom_tolerance_allows_larger_balance():
    assert is_fee_cleared(100.0, 99.98, tolerance=0.02) is True


def test_custom_tolerance_rejects_balance_beyond_limit():
    assert is_fee_cleared(100.0, 99.97, tolerance=0.02) is False


def test_zero_tolerance_requires_full_payment():
    assert is_fee_cleared(100.0, 100.0, tolerance=0) is True
    assert is_fee_cleared(100.0, 99.99, tolerance=0) is False


def test_negative_tolerance_does_not_clear_exact_payment():
    assert is_fee_cleared(100.0, 100.0, tolerance=-0.01) is False


def test_zero_fee_is_cleared():
    assert is_fee_cleared(0, 0) is True


def test_overpaid_zero_fee_is_cleared():
    assert is_fee_cleared(0, 50) is True


def test_tiny_unpaid_balance_is_covered_by_default_tolerance():
    assert is_fee_cleared(0.01, 0) is True


@pytest.mark.parametrize(
    "total_fee, amount_paid",
    [
        (-1, 0),
        (100, -1),
        (-1, -1),
        (0, -0.01),
        (-0.01, 0),
    ],
)
def test_negative_amounts_are_not_cleared(total_fee, amount_paid):
    assert is_fee_cleared(total_fee, amount_paid) is False


@pytest.mark.parametrize(
    "total_fee, amount_paid",
    [
        ("100", 50),
        (100, "50"),
        (None, 0),
        (0, None),
        ([], 0),
        (0, {}),
    ],
)
def test_non_numeric_amounts_raise_type_error(total_fee, amount_paid):
    with pytest.raises(TypeError):
        is_fee_cleared(total_fee, amount_paid)


@pytest.mark.parametrize("tolerance", [None, "0.01", []])
def test_non_numeric_tolerance_raises_type_error(tolerance):
    with pytest.raises(TypeError):
        is_fee_cleared(100, 100, tolerance=tolerance)
