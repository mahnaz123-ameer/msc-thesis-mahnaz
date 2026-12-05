import pytest
from fraud import calculate_fraud_probability


@pytest.mark.parametrize("score, expected", [
    (50, 42.5),
    (20, 17.0),
    (33, 28.05),
    (80, 68.0),
])
def test_normal_scores(score, expected):
    assert calculate_fraud_probability(score) == pytest.approx(expected)


def test_zero_score():
    assert calculate_fraud_probability(0) == 0.0


def test_max_score():
    assert calculate_fraud_probability(100) == 85.0


def test_float_score_rounded():
    assert calculate_fraud_probability(12.345) == pytest.approx(10.49, abs=0.01)


def test_just_below_zero_returns_none():
    assert calculate_fraud_probability(-0.01) is None


def test_negative_returns_none():
    assert calculate_fraud_probability(-10) is None


def test_just_above_hundred_returns_none():
    assert calculate_fraud_probability(100.01) is None


def test_large_returns_none():
    assert calculate_fraud_probability(1000) is None


def test_none_raises():
    with pytest.raises(TypeError):
        calculate_fraud_probability(None)


def test_string_raises():
    with pytest.raises(TypeError):
        calculate_fraud_probability("50")
