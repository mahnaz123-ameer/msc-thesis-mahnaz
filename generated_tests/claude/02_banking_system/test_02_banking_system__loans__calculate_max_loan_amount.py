import pytest
from loans import calculate_max_loan_amount


def test_personal_excellent_credit():
    assert calculate_max_loan_amount(50000, 800) == pytest.approx(600000.0)


def test_personal_good_credit():
    assert calculate_max_loan_amount(50000, 720) == pytest.approx(550000.0)


def test_personal_fair_credit():
    assert calculate_max_loan_amount(50000, 680) == pytest.approx(500000)


def test_personal_poor_credit():
    assert calculate_max_loan_amount(50000, 600) == pytest.approx(400000.0)


@pytest.mark.parametrize("score, factor", [
    (750, 1.2),
    (749, 1.1),
    (700, 1.1),
    (699, 1.0),
    (650, 1.0),
    (649, 0.8),
])
def test_credit_score_boundaries(score, factor):
    assert calculate_max_loan_amount(1000, score) == pytest.approx(10000 * factor)


@pytest.mark.parametrize("loan_type, multiplier", [
    ("personal", 10),
    ("home", 60),
    ("car", 24),
    ("education", 36),
])
def test_loan_type_multipliers(loan_type, multiplier):
    assert calculate_max_loan_amount(1000, 660, loan_type) == pytest.approx(1000 * multiplier)


def test_home_loan_excellent_credit():
    assert calculate_max_loan_amount(50000, 780, "home") == pytest.approx(3600000.0)


def test_unknown_loan_type_uses_default_multiplier():
    assert calculate_max_loan_amount(1000, 660, "boat") == pytest.approx(10000)


def test_zero_or_negative_credit_score():
    assert calculate_max_loan_amount(1000, 0) == pytest.approx(8000.0)
    assert calculate_max_loan_amount(1000, -100) == pytest.approx(8000.0)


def test_zero_income_returns_none():
    assert calculate_max_loan_amount(0, 800) is None


def test_negative_income_returns_none():
    assert calculate_max_loan_amount(-5000, 800) is None


def test_none_income_raises():
    with pytest.raises(TypeError):
        calculate_max_loan_amount(None, 800)


def test_none_credit_score_raises():
    with pytest.raises(TypeError):
        calculate_max_loan_amount(1000, None)
