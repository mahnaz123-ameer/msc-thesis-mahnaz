import pytest
from lab import get_all_results_summary


def test_summary_with_normal_abnormal_and_pending():
    orders = {
        "L001": {
            "tests": ["WBC", "RBC", "HGB", "PLT"],
            "results": {
                "WBC": {"is_normal": False},
                "RBC": {"is_normal": True},
                "HGB": {"is_normal": True},
            },
        }
    }
    assert get_all_results_summary(orders, "L001") == {
        "total_tests": 3,
        "normal": 2,
        "abnormal": 1,
        "pending": 1,
    }


def test_summary_no_results_all_pending():
    orders = {
        "L001": {
            "tests": ["WBC", "RBC"],
            "results": {},
        }
    }
    assert get_all_results_summary(orders, "L001") == {
        "total_tests": 0,
        "normal": 0,
        "abnormal": 0,
        "pending": 2,
    }


def test_summary_empty_tests_and_results():
    orders = {"L001": {"tests": [], "results": {}}}
    assert get_all_results_summary(orders, "L001") == {
        "total_tests": 0,
        "normal": 0,
        "abnormal": 0,
        "pending": 0,
    }


def test_summary_ignores_non_bool_is_normal_for_counts():
    orders = {
        "L001": {
            "tests": ["A", "B", "C"],
            "results": {
                "A": {"is_normal": None},
                "B": {"is_normal": 1},
                "C": {"is_normal": 0},
            },
        }
    }
    assert get_all_results_summary(orders, "L001") == {
        "total_tests": 3,
        "normal": 0,
        "abnormal": 0,
        "pending": 0,
    }


def test_missing_order_returns_none():
    assert get_all_results_summary({}, "L001") is None
    assert get_all_results_summary({"L001": {"tests": [], "results": {}}}, "L999") is None


def test_missing_keys_raise_key_error():
    with pytest.raises(KeyError):
        get_all_results_summary({"L001": {"tests": []}}, "L001")
    with pytest.raises(KeyError):
        get_all_results_summary({"L001": {"results": {}}}, "L001")
