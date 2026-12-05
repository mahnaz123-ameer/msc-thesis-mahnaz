import pytest
from rider import redeem_loyalty_points


def make_riders(points=100, balance=0):
    return {"u1": {"loyalty_points": points, "wallet_balance": balance}}


def test_redeem_default_rate():
    riders = make_riders()
    credit, msg = redeem_loyalty_points(riders, "u1", 40)
    assert credit == 20.0
    assert msg == "Redeemed 40 points for 20.0 credit"
    assert riders["u1"]["loyalty_points"] == 60
    assert riders["u1"]["wallet_balance"] == 20.0


def test_redeem_all_points():
    riders = make_riders(100, 10)
    credit, _ = redeem_loyalty_points(riders, "u1", 100)
    assert credit == 50.0
    assert riders["u1"]["loyalty_points"] == 0
    assert riders["u1"]["wallet_balance"] == 60.0


def test_custom_value_per_point():
    riders = make_riders()
    credit, msg = redeem_loyalty_points(riders, "u1", 10, value_per_point=2)
    assert credit == 20
    assert msg == "Redeemed 10 points for 20 credit"


def test_credit_rounded():
    riders = make_riders()
    credit, _ = redeem_loyalty_points(riders, "u1", 3, value_per_point=0.3333)
    assert credit == 1.0


def test_one_point():
    riders = make_riders()
    credit, _ = redeem_loyalty_points(riders, "u1", 1)
    assert credit == 0.5


def test_rider_not_found():
    assert redeem_loyalty_points(make_riders(), "u2", 10) == (None, "Rider not found")


def test_zero_points_invalid():
    riders = make_riders()
    assert redeem_loyalty_points(riders, "u1", 0) == (None, "Invalid points")
    assert riders["u1"]["loyalty_points"] == 100


def test_negative_points_invalid():
    assert redeem_loyalty_points(make_riders(), "u1", -10) == (None, "Invalid points")


def test_insufficient_points():
    riders = make_riders(10, 5)
    assert redeem_loyalty_points(riders, "u1", 11) == (None, "Insufficient points")
    assert riders["u1"]["loyalty_points"] == 10
    assert riders["u1"]["wallet_balance"] == 5


def test_check_order():
    assert redeem_loyalty_points({}, "u1", -1) == (None, "Rider not found")
    assert redeem_loyalty_points(make_riders(0), "u1", 0) == (None, "Invalid points")


def test_missing_wallet_key_raises():
    with pytest.raises(KeyError):
        redeem_loyalty_points({"u1": {"loyalty_points": 10}}, "u1", 5)


def test_string_points_raises():
    with pytest.raises(TypeError):
        redeem_loyalty_points(make_riders(), "u1", "10")
