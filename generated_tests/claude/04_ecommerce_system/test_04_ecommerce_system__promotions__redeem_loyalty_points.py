import pytest
from promotions import redeem_loyalty_points


def test_redeem_default_value():
    loyalty = {"u1": 100}
    assert redeem_loyalty_points(loyalty, "u1", 40) == (20.0, "Points redeemed")
    assert loyalty["u1"] == 60


def test_redeem_all_points():
    loyalty = {"u1": 100}
    assert redeem_loyalty_points(loyalty, "u1", 100) == (50.0, "Points redeemed")
    assert loyalty["u1"] == 0


def test_custom_value_per_point():
    loyalty = {"u1": 100}
    assert redeem_loyalty_points(loyalty, "u1", 30, value_per_point=1.25) == (37.5, "Points redeemed")


def test_rounding():
    loyalty = {"u1": 10}
    assert redeem_loyalty_points(loyalty, "u1", 3, value_per_point=0.333)[0] == 1.0


def test_unknown_user():
    assert redeem_loyalty_points({}, "u1", 10) == (None, "No loyalty points")


def test_more_than_balance():
    loyalty = {"u1": 10}
    assert redeem_loyalty_points(loyalty, "u1", 11) == (None, "Insufficient points")
    assert loyalty["u1"] == 10


def test_zero_points():
    loyalty = {"u1": 10}
    assert redeem_loyalty_points(loyalty, "u1", 0) == (None, "Insufficient points")


def test_negative_points():
    loyalty = {"u1": 10}
    assert redeem_loyalty_points(loyalty, "u1", -5) == (None, "Insufficient points")
    assert loyalty["u1"] == 10


def test_user_with_zero_balance():
    assert redeem_loyalty_points({"u1": 0}, "u1", 1) == (None, "Insufficient points")


def test_non_numeric_points_raises():
    with pytest.raises(TypeError):
        redeem_loyalty_points({"u1": 10}, "u1", "5")
