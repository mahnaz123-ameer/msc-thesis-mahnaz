import pytest
from lab import get_abnormal_results


def _orders():
    return {
        "L1": {
            "results": {
                "CBC": {"value": 20, "is_normal": False},
                "LFT": {"value": 5, "is_normal": True},
                "TSH": {"value": 9, "is_normal": False},
                "XRAY": {"value": "clear"},
                "MRI": {"value": "n/a", "is_normal": None},
            }
        }
    }


def test_returns_only_abnormal():
    result = get_abnormal_results(_orders(), "L1")
    assert set(result) == {"CBC", "TSH"}
    assert result["CBC"] == {"value": 20, "is_normal": False}


def test_missing_is_normal_key_excluded():
    assert "XRAY" not in get_abnormal_results(_orders(), "L1")


def test_none_is_normal_excluded():
    assert "MRI" not in get_abnormal_results(_orders(), "L1")


def test_falsy_but_not_false_excluded():
    orders = {"L1": {"results": {"A": {"is_normal": 0}, "B": {"is_normal": ""}}}}
    assert get_abnormal_results(orders, "L1") == {}


def test_all_normal_returns_empty():
    orders = {"L1": {"results": {"A": {"is_normal": True}}}}
    assert get_abnormal_results(orders, "L1") == {}


def test_no_results_returns_empty():
    orders = {"L1": {"results": {}}}
    assert get_abnormal_results(orders, "L1") == {}


def test_order_not_found_returns_empty():
    assert get_abnormal_results(_orders(), "L99") == {}


def test_empty_orders_returns_empty():
    assert get_abnormal_results({}, "L1") == {}


def test_does_not_mutate_input():
    orders = _orders()
    get_abnormal_results(orders, "L1")
    assert len(orders["L1"]["results"]) == 5


def test_order_missing_results_key_raises():
    with pytest.raises(KeyError):
        get_abnormal_results({"L1": {}}, "L1")
