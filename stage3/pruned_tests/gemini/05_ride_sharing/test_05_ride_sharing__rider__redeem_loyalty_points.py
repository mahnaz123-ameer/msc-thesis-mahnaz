import pytest
from rider import redeem_loyalty_points


def test_redeem_loyalty_points_normal_and_custom_rate():
    riders = {"U1": {"loyalty_points": 100, "wallet_balance": 10}}
    credit, msg = redeem_loyalty_points(riders, "U1", 40)
    assert credit == 20.0
    assert msg == "Redeemed 40 points for 20.0 credit"
    assert riders["U1"]["loyalty_points"] == 60
    assert riders["U1"]["wallet_balance"] == 30.0

    credit2, _ = redeem_loyalty_points(riders, "U1", 60, value_per_point=0.25)
    assert credit2 == 15.0
    assert riders["U1"]["loyalty_points"] == 0
    assert riders["U1"]["wallet_balance"] == 45.0


def test_redeem_loyalty_points_rider_not_found():
    assert redeem_loyalty_points({}, "U1", 10) == (None, "Rider not found")


@pytest.mark.parametrize("pts", [0, -5])
def test_redeem_loyalty_points_invalid_points(pts):
    riders = {"U1": {"loyalty_points": 50, "wallet_balance": 0}}
    assert redeem_loyalty_points(riders, "U1", pts) == (None, "Invalid points")


def test_redeem_loyalty_points_insufficient():
    riders = {"U1": {"loyalty_points": 20, "wallet_balance": 0}}
    credit, msg = redeem_loyalty_points(riders, "U1", 21)
    assert credit is None
    assert msg == "Insufficient points"
    assert riders["U1"]["loyalty_points"] == 20
