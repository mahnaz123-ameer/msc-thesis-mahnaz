import pytest
from order import get_orders_by_status


@pytest.fixture
def orders():
    return {
        "o1": {"status": "pending", "total": 10},
        "o2": {"status": "delivered", "total": 20},
        "o3": {"status": "pending", "total": 30},
        "o4": {"status": "cancelled", "total": 40},
    }


def test_returns_matching_orders(orders):
    result = get_orders_by_status(orders, "pending")
    assert set(result) == {"o1", "o3"}
    assert result["o1"] is orders["o1"]


def test_single_match(orders):
    assert get_orders_by_status(orders, "delivered") == {"o2": orders["o2"]}


def test_no_match_returns_empty(orders):
    assert get_orders_by_status(orders, "shipped") == {}


def test_empty_orders():
    assert get_orders_by_status({}, "pending") == {}


def test_status_case_sensitive(orders):
    assert get_orders_by_status(orders, "PENDING") == {}


def test_does_not_modify_input(orders):
    before = dict(orders)
    get_orders_by_status(orders, "pending")
    assert orders == before


def test_none_status_matches_nothing(orders):
    assert get_orders_by_status(orders, None) == {}


def test_missing_status_key_raises():
    with pytest.raises(KeyError):
        get_orders_by_status({"o1": {"total": 5}}, "pending")
