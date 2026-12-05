import pytest
from seller import calculate_seller_performance_score


@pytest.fixture
def fake_rating(monkeypatch):
    """Replace the module-level get_seller_rating helper with a controllable stub."""
    holder = {"value": 0.0}

    def _fake(sellers, seller_id):
        return holder["value"]

    monkeypatch.setitem(calculate_seller_performance_score.__globals__, "get_seller_rating", _fake)
    return holder


def test_unknown_seller_returns_none():
    assert calculate_seller_performance_score({}, "s1") is None


def test_perfect_score(fake_rating):
    fake_rating["value"] = 5
    sellers = {"s1": {"total_sales": 1000, "rating": [5]}}
    assert calculate_seller_performance_score(sellers, "s1") == 100.0


def test_mixed_score(fake_rating):
    fake_rating["value"] = 4
    sellers = {"s1": {"total_sales": 500, "rating": [4]}}
    # 4/5*60 = 48, 500/1000*40 = 20
    assert calculate_seller_performance_score(sellers, "s1") == 68.0


def test_sales_capped_at_1000(fake_rating):
    fake_rating["value"] = 0
    sellers = {"s1": {"total_sales": 5000, "rating": []}}
    assert calculate_seller_performance_score(sellers, "s1") == 40.0


def test_no_rating_and_no_sales(fake_rating):
    fake_rating["value"] = 0.0
    sellers = {"s1": {"total_sales": 0, "rating": []}}
    assert calculate_seller_performance_score(sellers, "s1") == 0


def test_none_rating_treated_as_zero(fake_rating):
    fake_rating["value"] = None
    sellers = {"s1": {"total_sales": 250, "rating": []}}
    assert calculate_seller_performance_score(sellers, "s1") == 10.0


def test_rounding(fake_rating):
    fake_rating["value"] = 4.33
    sellers = {"s1": {"total_sales": 333, "rating": []}}
    # 4.33/5*60 = 51.96, 333/1000*40 = 13.32
    assert calculate_seller_performance_score(sellers, "s1") == 65.28


def test_missing_total_sales_raises(fake_rating):
    with pytest.raises(KeyError):
        calculate_seller_performance_score({"s1": {"rating": []}}, "s1")


def test_non_numeric_sales_raises(fake_rating):
    with pytest.raises(TypeError):
        calculate_seller_performance_score({"s1": {"total_sales": "100", "rating": []}}, "s1")
