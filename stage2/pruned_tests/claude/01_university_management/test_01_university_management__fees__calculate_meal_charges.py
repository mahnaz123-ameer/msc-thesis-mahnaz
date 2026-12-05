import pytest
from fees import calculate_meal_charges


def test_default_full_plan():
    assert calculate_meal_charges(10) == 1500


def test_full_plan_explicit():
    assert calculate_meal_charges(1, "full") == 150


def test_half_plan():
    assert calculate_meal_charges(30, "half") == 2400


def test_dinner_only_plan():
    assert calculate_meal_charges(7, plan="dinner_only") == 350


def test_zero_days():
    assert calculate_meal_charges(0, "half") == 0


def test_negative_days_returns_none():
    assert calculate_meal_charges(-1) is None


def test_unknown_plan_returns_none():
    assert calculate_meal_charges(5, "breakfast") is None


def test_plan_case_sensitive():
    assert calculate_meal_charges(5, "FULL") is None


def test_empty_plan_returns_none():
    assert calculate_meal_charges(5, "") is None


def test_none_plan_returns_none():
    assert calculate_meal_charges(5, None) is None


def test_fractional_days():
    assert calculate_meal_charges(2.5, "dinner_only") == 125


def test_negative_days_checked_before_plan():
    assert calculate_meal_charges(-5, "bogus") is None


def test_large_days():
    assert calculate_meal_charges(365, "full") == 54750


def test_none_days_raises_type_error():
    with pytest.raises(TypeError):
        calculate_meal_charges(None)


def test_string_days_raises_type_error():
    with pytest.raises(TypeError):
        calculate_meal_charges("10")


def test_unhashable_plan_raises_type_error():
    with pytest.raises(TypeError):
        calculate_meal_charges(5, {"full"})
