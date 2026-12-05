import pytest
from cards import add_reward_points


def test_add_reward_points_normal():
    cards = {
        "1234": {"reward_points": 50}
    }
    success, message = add_reward_points(cards, "1234", 250, points_per_100=1)
    assert success is True
    assert message == "2 points added"
    assert cards["1234"]["reward_points"] == 52


def test_add_reward_points_custom_multiplier():
    cards = {
        "5678": {"reward_points": 100}
    }
    success, message = add_reward_points(cards, "5678", 300, points_per_100=5)
    assert success is True
    assert message == "15 points added"
    assert cards["5678"]["reward_points"] == 115


def test_add_reward_points_exact_hundred():
    cards = {
        "1111": {"reward_points": 0}
    }
    success, message = add_reward_points(cards, "1111", 100)
    assert success is True
    assert message == "1 points added"
    assert cards["1111"]["reward_points"] == 1


def test_add_reward_points_less_than_hundred():
    cards = {
        "2222": {"reward_points": 10}
    }
    success, message = add_reward_points(cards, "2222", 99)
    assert success is True
    assert message == "0 points added"
    assert cards["2222"]["reward_points"] == 10


def test_add_reward_points_card_not_found():
    cards = {
        "1234": {"reward_points": 50}
    }
    success, message = add_reward_points(cards, "9999", 200)
    assert success is False
    assert message == "Card not found"
    assert cards["1234"]["reward_points"] == 50


def test_add_reward_points_zero_spend():
    cards = {
        "1234": {"reward_points": 50}
    }
    success, message = add_reward_points(cards, "1234", 0)
    assert success is False
    assert message == "Invalid spend amount"
    assert cards["1234"]["reward_points"] == 50


def test_add_reward_points_negative_spend():
    cards = {
        "1234": {"reward_points": 50}
    }
    success, message = add_reward_points(cards, "1234", -50)
    assert success is False
    assert message == "Invalid spend amount"
    assert cards["1234"]["reward_points"] == 50
