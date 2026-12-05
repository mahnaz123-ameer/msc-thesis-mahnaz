import pytest
from promotions import redeem_loyalty_points


def test_redeem_loyalty_points_normal():
    loyalty = {"u1": 100}
    discount, msg = redeem_loyalty_points(loyalty, "u1", 40)
    assert discount == 20.0
    assert msg == "Points redeemed"
    assert loyalty["u1"] == 60


def test_redeem_loyalty_points_custom_value_and_exact_balance():
    loyalty = {"u1": 33}
    discount, msg = redeem_loyalty_points(loyalty, "u1", 33, value_per_point=0.333)
    assert discount == round(33 * 0.333, 2)
    assert msg == "Points redeemed"
    assert loyalty["u1"] == 0


def test_redeem_loyalty_points_no_user():
    discount, msg = redeem_loyalty_points({}, "u1", 10)
    assert discount is None
    assert msg == "No loyalty points"


@pytest.mark.parametrize("pts", [0, -5, 101])
def test_redeem_loyalty_points_invalid_amount(pts):
    loyalty = {"u1": 100}
    discount, msg = redeem_loyalty_points(loyalty, "u1", pts)
    assert discount is None
    assert msg == "Insufficient points"
    assert loyalty["u1"] == 100


def test_redeem_loyalty_points_invalid_type():
    with pytest.raises(TypeError):
        redeem_loyalty_points({"u1": 100}, "u1", "10")
