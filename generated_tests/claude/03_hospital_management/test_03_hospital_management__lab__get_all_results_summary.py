import pytest
from lab import get_all_results_summary


def test_mixed_results_summary():
    orders = {
        "L1": {
            "tests": ["A", "B", "C", "D"],
            "results": {
                "A": {"is_normal": True},
                "B": {"is_normal": False},
                "C": {"is_normal": True},
            },
        }
    }
    assert get_all_results_summary(orders, "L1") == {
        "total_tests": 3,
        "normal": 2,
        "abnormal": 1,
        "pending": 1,
    }


def test_no_results_all_pending():
    orders = {"L1": {"tests": ["A", "B"], "results": {}}}
    assert get_all_results_summary(orders, "L1") == {
        "total_tests": 0, "normal": 0, "abnormal": 0, "pending": 2,
    }


def test_all_results_complete():
    orders = {"L1": {"tests": ["A"], "results": {"A": {"is_normal": False}}}}
    assert get_all_results_summary(orders, "L1") == {
        "total_tests": 1, "normal": 0, "abnormal": 1, "pending": 0,
    }


def test_results_without_is_normal_counted_in_total_only():
    orders = {"L1": {"tests": ["A", "B"], "results": {"A": {}, "B": {"is_normal": None}}}}
    summary = get_all_results_summary(orders, "L1")
    assert summary["total_tests"] == 2
    assert summary["normal"] == 0
    assert summary["abnormal"] == 0
    assert summary["pending"] == 0


def test_truthy_non_bool_not_counted_as_normal():
    orders = {"L1": {"tests": ["A"], "results": {"A": {"is_normal": 1}}}}
    assert get_all_results_summary(orders, "L1")["normal"] == 0


def test_empty_tests_and_results():
    orders = {"L1": {"tests": [], "results": {}}}
    assert get_all_results_summary(orders, "L1") == {
        "total_tests": 0, "normal": 0, "abnormal": 0, "pending": 0,
    }


def test_more_results_than_tests_gives_negative_pending():
    orders = {"L1": {"tests": ["A"], "results": {"A": {"is_normal": True}, "B": {"is_normal": True}}}}
    assert get_all_results_summary(orders, "L1")["pending"] == -1


def test_order_not_found_returns_none():
    assert get_all_results_summary({}, "L1") is None


def test_order_missing_results_raises():
    with pytest.raises(KeyError):
        get_all_results_summary({"L1": {"tests": []}}, "L1")
