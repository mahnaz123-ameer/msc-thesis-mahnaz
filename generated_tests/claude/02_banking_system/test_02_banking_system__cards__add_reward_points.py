import pytest
from cards import add_reward_points


@pytest.fixture
def cards():
    return {"C1": {"reward_points": 0}, "C2": {"reward_points": 50}}


def test_default_rate(cards):
    assert add_reward_points(cards, "C1", 500) == (True, "5 points added")
    assert cards["C1"]["reward_points"] == 5


def test_custom_rate(cards):
    assert add_reward_points(cards, "C1", 500, points_per_100=3) == (True, "15 points added")
    assert cards["C1"]["reward_points"] == 15


def test_points_accumulate(cards):
    add_reward_points(cards, "C2", 250)
    assert cards["C2"]["reward_points"] == 52


def test_partial_hundred_truncated(cards):
    assert add_reward_points(cards, "C1", 199.99) == (True, "1 points added")
    assert cards["C1"]["reward_points"] == 1


def test_spend_below_100_gives_zero_points(cards):
    assert add_reward_points(cards, "C1", 99) == (True, "0 points added")
    assert cards["C1"]["reward_points"] == 0


def test_exactly_100(cards):
    assert add_reward_points(cards, "C1", 100) == (True, "1 points added")


def test_zero_points_per_100(cards):
    assert add_reward_points(cards, "C1", 1000, points_per_100=0) == (True, "0 points added")


def test_zero_spend_rejected(cards):
    assert add_reward_points(cards, "C1", 0) == (False, "Invalid spend amount")
    assert cards["C1"]["reward_points"] == 0


def test_negative_spend_rejected(cards):
    assert add_reward_points(cards, "C1", -100) == (False, "Invalid spend amount")


def test_unknown_card(cards):
    assert add_reward_points(cards, "X", 100) == (False, "Card not found")


def test_none_spend_raises(cards):
    with pytest.raises(TypeError):
        add_reward_points(cards, "C1", None)


def test_missing_reward_points_key_raises():
    with pytest.raises(KeyError):
        add_reward_points({"C1": {}}, "C1", 100)
