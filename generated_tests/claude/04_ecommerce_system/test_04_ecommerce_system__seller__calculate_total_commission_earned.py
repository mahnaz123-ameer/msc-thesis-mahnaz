import pytest
from seller import calculate_total_commission_earned


def test_total_commission_multiple_sales():
    assert calculate_total_commission_earned({}, [100, 200], "electronics") == 24.0


def test_total_commission_single_sale():
    assert calculate_total_commission_earned({}, [1000], "beauty") == 150.0


def test_total_commission_unknown_category():
    assert calculate_total_commission_earned({}, [100, 100, 100], "toys") == 30.0


def test_total_commission_case_insensitive():
    assert calculate_total_commission_earned({}, [500], "Clothing") == 60.0


def test_total_commission_empty_records():
    assert calculate_total_commission_earned({}, [], "electronics") == 0


def test_total_commission_sellers_argument_ignored():
    sellers = {"s1": {"active": True}}
    assert calculate_total_commission_earned(sellers, [100], "food") == 5.0
    assert calculate_total_commission_earned(None, [100], "food") == 5.0


def test_total_commission_zero_sales():
    assert calculate_total_commission_earned({}, [0, 0], "books") == 0


def test_total_commission_accepts_tuple():
    assert calculate_total_commission_earned({}, (100, 200), "books") == 30.0


def test_total_commission_rounded():
    result = calculate_total_commission_earned({}, [0.1, 0.2], "books")
    assert result == 0.03


def test_total_commission_none_records_raises():
    with pytest.raises(TypeError):
        calculate_total_commission_earned({}, None, "books")


def test_total_commission_string_amount_raises():
    with pytest.raises(TypeError):
        calculate_total_commission_earned({}, ["100"], "books")


def test_total_commission_none_category_raises():
    with pytest.raises(AttributeError):
        calculate_total_commission_earned({}, [100], None)
