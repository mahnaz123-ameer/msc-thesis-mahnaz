import pytest
from fraud import calculate_risk_score


def test_calculate_risk_score_empty_factors():
    """Test that an empty dictionary returns a score of 0."""
    assert calculate_risk_score({}) == 0


def test_calculate_risk_score_none_factors():
    """Test that falsy / empty input handling works (if empty dict is passed)."""
    # The function checks `if not factors: return 0`
    assert calculate_risk_score({}) == 0


def test_calculate_risk_score_single_true_factors():
    """Test each individual factor when set to True."""
    assert calculate_risk_score({"amount_anomaly": True}) == 30
    assert calculate_risk_score({"velocity": True}) == 25
    assert calculate_risk_score({"location_mismatch": True}) == 35
    assert calculate_risk_score({"odd_hour": True}) == 10


def test_calculate_risk_score_all_false_factors():
    """Test when all factors are set to False."""
    factors = {
        "amount_anomaly": False,
        "velocity": False,
        "location_mismatch": False,
        "odd_hour": False,
    }
    assert calculate_risk_score(factors) == 0


def test_calculate_risk_score_mixed_factors():
    """Test a combination of True and False factors."""
    # amount_anomaly (30) + odd_hour (10) = 40
    factors = {
        "amount_anomaly": True,
        "velocity": False,
        "location_mismatch": False,
        "odd_hour": True,
    }
    assert calculate_risk_score(factors) == 40


def test_calculate_risk_score_max_cap():
    """Test that the score correctly caps at 100."""
    # 30 + 25 + 35 + 10 = 100
    all_true = {
        "amount_anomaly": True,
        "velocity": True,
        "location_mismatch": True,
        "odd_hour": True,
    }
    assert calculate_risk_score(all_true) == 100

    # Exceeding 100 if weights were higher, but with max weights sum is 100.
    # Let's test with extra unknown factors that evaluate to True (weight 0)
    # plus all true factors to ensure it doesn't exceed 100.
    exceeding_factors = {
        "amount_anomaly": True,
        "velocity": True,
        "location_mismatch": True,
        "odd_hour": True,
        "extra_factor": True,
    }
    assert calculate_risk_score(exceeding_factors) == 100


def test_calculate_risk_score_unknown_keys():
    """Test that unknown keys in the dictionary are ignored or handled safely."""
    factors = {
        "unknown_key": True,
        "amount_anomaly": True,
    }
    assert calculate_risk_score(factors) == 30


def test_calculate_risk_score_falsy_values():
    """Test that non-boolean truthy/falsy values are handled appropriately (if applicable)."""
    # The function checks `if v`, so integers like 1 or strings like "yes" count as True, 
    # and 0 or "" count as False.
    factors = {
        "amount_anomaly": 1,
        "velocity": 0,
        "location_mismatch": "",
        "odd_hour": "yes",
    }
    # amount_anomaly (30) + odd_hour (10) = 40
    assert calculate_risk_score(factors) == 40
