import pytest
from fees import calculate_meal_charges


def test_calculate_meal_charges_full_plan():
    # Normal case: 5 days with default 'full' plan (150 per day)
    assert calculate_meal_charges(5, "full") == 750


def test_calculate_meal_charges_default_plan():
    # Normal case: 4 days using the default plan ('full')
    assert calculate_meal_charges(4) == 600


def test_calculate_meal_charges_half_plan():
    # Normal case: 10 days with 'half' plan (80 per day)
    assert calculate_meal_charges(10, "half") == 800


def test_calculate_meal_charges_dinner_only_plan():
    # Normal case: 3 days with 'dinner_only' plan (50 per day)
    assert calculate_meal_charges(3, "dinner_only") == 150


def test_calculate_meal_charges_zero_days():
    # Edge case: 0 days should result in 0 charges regardless of plan
    assert calculate_meal_charges(0, "full") == 0
    assert calculate_meal_charges(0, "half") == 0
    assert calculate_meal_charges(0, "dinner_only") == 0


def test_calculate_meal_charges_negative_days():
    # Edge/Invalid case: negative days should return None
    assert calculate_meal_charges(-1, "full") is None
    assert calculate_meal_charges(-5, "half") is None


def test_calculate_meal_charges_invalid_plan():
    # Invalid case: unknown meal plan should return None
    assert calculate_meal_charges(5, "breakfast_only") is None
    assert calculate_meal_charges(5, "") is None
    assert calculate_meal_charges(5, "INVALID") is None
