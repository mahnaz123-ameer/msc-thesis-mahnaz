import pytest
from cards import redeem_reward_points


@pytest.fixture
def cards():
    return {"C1": {"reward_points": 1000}, "C2": {"reward_points": 0}}


def test_redeem_default_value(cards):
    assert redeem_reward_points(cards, "C1", 400) == 100.0
    assert cards["C1"]["reward_points"] == 600


def test_redeem_custom_value(cards):
    assert redeem_reward_points(cards, "C1", 100, value_per_point=0.5) == 50.0


def test_redeem_all_points(cards):
    assert redeem_reward_points(cards, "C1", 1000) == 250.0
    assert cards["C1"]["reward_points"] == 0


def test_redeem_single_point(cards):
    assert redeem_reward_points(cards, "C1", 1) == 0.25


def test_result_rounded(cards):
    assert redeem_reward_points(cards, "C1", 1, value_per_point=0.333) == 0.33


def test_more_points_than_available(cards):
    assert redeem_reward_points(cards, "C1", 1001) is None
    assert cards["C1"]["reward_points"] == 1000


def test_redeem_from_zero_balance(cards):
    assert redeem_reward_points(cards, "C2", 1) is None


def test_zero_points_returns_none(cards):
    assert redeem_reward_points(cards, "C1", 0) is None
    assert cards["C1"]["reward_points"] == 1000


def test_negative_points_returns_none(cards):
    assert redeem_reward_points(cards, "C1", -10) is None
    assert cards["C1"]["reward_points"] == 1000


def test_unknown_card_returns_none(cards):
    assert redeem_reward_points(cards, "X", 10) is None


def test_none_points_raises(cards):
    with pytest.raises(TypeError):
        redeem_reward_points(cards, "C1", None)
