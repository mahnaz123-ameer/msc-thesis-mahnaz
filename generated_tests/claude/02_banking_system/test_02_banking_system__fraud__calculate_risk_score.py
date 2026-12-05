import pytest
from fraud import calculate_risk_score


@pytest.mark.parametrize("key, weight", [
    ("amount_anomaly", 30),
    ("velocity", 25),
    ("location_mismatch", 35),
    ("odd_hour", 10),
])
def test_single_factor_weight(key, weight):
    assert calculate_risk_score({key: True}) == weight


def test_all_factors_true():
    factors = {"amount_anomaly": True, "velocity": True, "location_mismatch": True, "odd_hour": True}
    assert calculate_risk_score(factors) == 100


def test_combination_of_factors():
    assert calculate_risk_score({"amount_anomaly": True, "location_mismatch": True}) == 65


def test_false_factors_ignored():
    factors = {"amount_anomaly": False, "velocity": True, "location_mismatch": False, "odd_hour": True}
    assert calculate_risk_score(factors) == 35


def test_all_factors_false():
    factors = {"amount_anomaly": False, "velocity": False, "location_mismatch": False, "odd_hour": False}
    assert calculate_risk_score(factors) == 0


def test_unknown_keys_ignored():
    assert calculate_risk_score({"unknown": True, "velocity": True}) == 25


def test_only_unknown_keys():
    assert calculate_risk_score({"foo": True, "bar": True}) == 0


def test_truthy_values_count():
    assert calculate_risk_score({"amount_anomaly": 1, "odd_hour": "yes"}) == 40


def test_falsy_values_do_not_count():
    assert calculate_risk_score({"amount_anomaly": 0, "odd_hour": None, "velocity": ""}) == 0


def test_score_never_exceeds_100():
    factors = {"amount_anomaly": True, "velocity": True, "location_mismatch": True, "odd_hour": True, "x": True}
    assert calculate_risk_score(factors) <= 100


def test_empty_dict_returns_zero():
    assert calculate_risk_score({}) == 0


def test_none_returns_zero():
    assert calculate_risk_score(None) == 0


def test_list_input_raises():
    with pytest.raises(AttributeError):
        calculate_risk_score(["velocity"])
