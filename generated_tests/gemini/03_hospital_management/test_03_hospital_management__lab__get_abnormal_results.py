import pytest
from lab import get_abnormal_results


def test_mixed_normal_and_abnormal_results():
    orders = {
        "L001": {
            "results": {
                "WBC": {"value": 15.0, "is_normal": False},
                "RBC": {"value": 4.8, "is_normal": True},
                "HGB": {"value": 9.5, "is_normal": False},
            }
        }
    }
    res = get_abnormal_results(orders, "L001")
    assert res == {
        "WBC": {"value": 15.0, "is_normal": False},
        "HGB": {"value": 9.5, "is_normal": False},
    }


def test_all_normal_results_returns_empty():
    orders = {
        "L001": {
            "results": {
                "RBC": {"value": 4.8, "is_normal": True},
            }
        }
    }
    assert get_abnormal_results(orders, "L001") == {}


def test_empty_results_returns_empty():
    orders = {"L001": {"results": {}}}
    assert get_abnormal_results(orders, "L001") == {}


def test_non_boolean_false_or_missing_is_normal_excluded():
    orders = {
        "L001": {
            "results": {
                "A": {"value": 1, "is_normal": None},
                "B": {"value": 2, "is_normal": 0},
                "C": {"value": 3},
                "D": {"value": 4, "is_normal": False},
            }
        }
    }
    assert get_abnormal_results(orders, "L001") == {
        "D": {"value": 4, "is_normal": False}
    }


def test_missing_order_id_or_empty_orders():
    orders = {"L001": {"results": {"WBC": {"is_normal": False}}}}
    assert get_abnormal_results(orders, "L999") == {}
    assert get_abnormal_results({}, "L001") == {}


def test_missing_results_key_raises_key_error():
    orders = {"L001": {}}
    with pytest.raises(KeyError):
        get_abnormal_results(orders, "L001")
