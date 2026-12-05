import pytest
from cards import redeem_reward_points


def test_redeem_normal_case():
    cards = {
        "1234": {"reward_points": 1000}
    }
    # 100 points at 0.25 = 25.0
    result = redeem_reward_points(cards, "1234", 100, value_per_point=0.25)
    
    assert result == 25.0
    assert cards["1234"]["reward_points"] == 900


def test_redeem_default_value_per_point():
    cards = {
        "1234": {"reward_points": 500}
    }
    # Default value_per_point is 0.25. 200 * 0.25 = 50.0
    result = redeem_reward_points(cards, "1234", 200)
    
    assert result == 50.0
    assert cards["1234"]["reward_points"] == 300


def test_redeem_custom_value_per_point():
    cards = {
        "5678": {"reward_points": 1000}
    }
    # 400 points at 0.10 = 40.0
    result = redeem_reward_points(cards, "5678", 400, value_per_point=0.10)
    
    assert result == 40.0
    assert cards["5678"]["reward_points"] == 600


def test_redeem_exact_points():
    cards = {
        "1111": {"reward_points": 250}
    }
    result = redeem_reward_points(cards, "1111", 250, value_per_point=0.25)
    
    assert result == 62.5
    assert cards["1111"]["reward_points"] == 0


def test_card_not_found():
    cards = {
        "1234": {"reward_points": 1000}
    }
    result = redeem_reward_points(cards, "9999", 100)
    
    assert result is None
    # Ensure original dictionary is unmodified
    assert cards["1234"]["reward_points"] == 1000


def test_zero_points():
    cards = {
        "1234": {"reward_points": 1000}
    }
    result = redeem_reward_points(cards, "1234", 0)
    
    assert result is None
    assert cards["1234"]["reward_points"] == 1000


def test_negative_points():
    cards = {
        "1234": {"reward_points": 1000}
    }
    result = redeem_reward_points(cards, "1234", -50)
    
    assert result is None
    assert cards["1234"]["reward_points"] == 1000


def test_insufficient_points():
    cards = {
        "1234": {"reward_points": 50}
    }
    result = redeem_reward_points(cards, "1234", 100)
    
    assert result is None
    # Points should remain unchanged if redemption fails due to insufficient balance
    assert cards["1234"]["reward_points"] == 50


def test_rounding_result():
    cards = {
        "1234": {"reward_points": 100}
    }
    # 3 * 0.333 = 0.999 -> should round to 1.0
    result = redeem_reward_points(cards, "1234", 3, value_per_point=0.333)
    
    assert result == 1.0
    assert cards["1234"]["reward_points"] == 97
