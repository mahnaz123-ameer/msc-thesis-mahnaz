import pytest
from seller import calculate_commission


def test_calculate_commission_electronics():
    # 8% of 100.00 = 8.00
    assert calculate_commission(100.00, "electronics") == 8.00


def test_calculate_commission_clothing():
    # 12% of 50.00 = 6.00
    assert calculate_commission(50.00, "clothing") == 6.00


def test_calculate_commission_food():
    # 5% of 200.00 = 10.00
    assert calculate_commission(200.00, "food") == 10.00


def test_calculate_commission_beauty():
    # 15% of 40.00 = 6.00
    assert calculate_commission(40.00, "beauty") == 6.00


def test_calculate_commission_books():
    # 10% of 75.50 = 7.55
    assert calculate_commission(75.50, "books") == 7.55


def test_calculate_commission_home():
    # 10% of 120.00 = 12.00
    assert calculate_commission(120.00, "home") == 12.00


def test_calculate_commission_sports():
    # 12% of 150.00 = 18.00
    assert calculate_commission(150.00, "sports") == 18.00


def test_calculate_commission_case_insensitive():
    # Category with mixed casing should resolve correctly (e.g., "Electronics" -> 8%)
    assert calculate_commission(100.00, "ElEcTrOnIcS") == 8.00


def test_calculate_commission_unknown_category_uses_default():
    # Unknown category defaults to 10%
    assert calculate_commission(100.00, "unknown_category") == 10.00


def test_calculate_commission_rounding():
    # 8% of 123.45 = 9.876 -> rounds to 9.88
    assert calculate_commission(123.45, "electronics") == 9.88


def test_calculate_commission_zero_sale():
    # Zero sale amount should result in zero commission
    assert calculate_commission(0.00, "electronics") == 0.00


def test_calculate_commission_negative_sale():
    # Negative sale amount (e.g., a refund) should return a negative commission
    assert calculate_commission(-100.00, "electronics") == -8.00


def test_calculate_commission_invalid_category_type():
    # If category is not a string, it should raise an AttributeError when calling .lower()
    with pytest.raises(AttributeError):
        calculate_commission(100.00, None)

    with pytest.raises(AttributeError):
        calculate_commission(100.00, 123)


def test_calculate_commission_invalid_sale_amount_type():
    # If sale_amount is not a number, it should raise a TypeError during multiplication
    with pytest.raises(TypeError):
        calculate_commission("one hundred", "electronics")
