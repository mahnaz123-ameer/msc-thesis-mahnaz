import pytest
from interest import compare_fd_plans


@pytest.fixture
def fake_maturity(monkeypatch):
    """Simple-interest stand-in for calculate_fixed_deposit_maturity so results are predictable."""
    def _fake(principal, rate, years, compounding="quarterly"):
        if principal <= 0 or rate <= 0 or years <= 0:
            return None
        return round(principal * (1 + rate / 100 * years), 2)
    monkeypatch.setitem(compare_fd_plans.__globals__, "calculate_fixed_deposit_maturity", _fake)
    return _fake


def test_returns_best_plan(fake_maturity):
    plans = [("A", 5, 1, "yearly"), ("B", 7, 1, "yearly"), ("C", 6, 1, "yearly")]
    assert compare_fd_plans(10000, plans) == {"plan": "B", "maturity": 10700.0, "interest": 700.0}


def test_longer_tenure_can_win(fake_maturity):
    plans = [("Short", 8, 1, "yearly"), ("Long", 6, 3, "yearly")]
    result = compare_fd_plans(10000, plans)
    assert result["plan"] == "Long"
    assert result["interest"] == 1800.0


def test_single_plan(fake_maturity):
    result = compare_fd_plans(5000, [("Only", 10, 2, "quarterly")])
    assert result == {"plan": "Only", "maturity": 6000.0, "interest": 1000.0}


def test_invalid_plans_skipped(fake_maturity):
    plans = [("Bad", 0, 1, "yearly"), ("Good", 5, 1, "yearly")]
    assert compare_fd_plans(10000, plans)["plan"] == "Good"


def test_all_invalid_plans_returns_none(fake_maturity):
    plans = [("Bad1", 0, 1, "yearly"), ("Bad2", 5, 0, "yearly")]
    assert compare_fd_plans(10000, plans) is None


def test_tie_returns_first(fake_maturity):
    plans = [("First", 5, 1, "yearly"), ("Second", 5, 1, "monthly")]
    assert compare_fd_plans(10000, plans)["plan"] == "First"


def test_with_real_maturity_higher_rate_wins():
    plans = [("Low", 5, 1, "yearly"), ("High", 9, 1, "yearly")]
    result = compare_fd_plans(10000, plans)
    assert result["plan"] == "High"
    assert result["maturity"] > 10000
    assert result["interest"] == pytest.approx(result["maturity"] - 10000, abs=0.01)


def test_empty_plans_returns_none():
    assert compare_fd_plans(10000, []) is None


def test_none_plans_returns_none():
    assert compare_fd_plans(10000, None) is None


def test_zero_principal_returns_none():
    assert compare_fd_plans(0, [("A", 5, 1, "yearly")]) is None


def test_negative_principal_returns_none():
    assert compare_fd_plans(-100, [("A", 5, 1, "yearly")]) is None


def test_malformed_plan_tuple_raises(fake_maturity):
    with pytest.raises(ValueError):
        compare_fd_plans(10000, [("A", 5, 1)])
