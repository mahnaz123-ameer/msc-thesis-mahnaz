from unittest.mock import patch
import pytest
from seller import calculate_seller_payout


@pytest.mark.parametrize(
    "sale_amount, category, shipping_subsidy, mock_commission, expected",
    [
        (100.0, "electronics", 0, 10.0, 90.0),
        (200.0, "clothing", 15.0, 20.0, 165.0),
        (50.55, "books", 2.0, 5.55, 43.0),
    ],
)
def test_calculate_seller_payout_normal_cases(
    sale_amount, category, shipping_subsidy, mock_commission, expected
):
    with patch("seller.calculate_commission", return_value=mock_commission):
        result = calculate_seller_payout(sale_amount, category, shipping_subsidy)
        assert result == expected


def test_calculate_seller_payout_default_shipping_subsidy():
    with patch("seller.calculate_commission", return_value=12.50):
        result = calculate_seller_payout(100.0, "home")
        assert result == 87.50


def test_calculate_seller_payout_zero_sale_amount():
    with patch("seller.calculate_commission", return_value=0.0):
        result = calculate_seller_payout(0.0, "books", 0.0)
        assert result == 0.0


def test_calculate_seller_payout_negative_payout_clamped_to_zero():
    # Commission + subsidy exceeds sale amount
    with patch("seller.calculate_commission", return_value=80.0):
        result = calculate_seller_payout(100.0, "electronics", 50.0)
        assert result == 0.0


def test_calculate_seller_payout_rounding():
    with patch("seller.calculate_commission", return_value=10.333):
        # 100 - 10.333 - 5.0 = 84.667 -> rounds to 84.67
        result = calculate_seller_payout(100.0, "gadgets", 5.0)
        assert result == 84.67


def test_calculate_seller_payout_invalid_types_propagates_or_fails():
    # If invalid types are passed, the underlying operations or mocked function
    # will handle it or raise an error (e.g., TypeError).
    with patch("seller.calculate_commission", side_effect=TypeError):
        with pytest.raises(TypeError):
            calculate_seller_payout("invalid", "category")
