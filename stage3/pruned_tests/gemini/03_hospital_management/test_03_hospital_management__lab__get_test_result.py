import pytest
from lab import get_test_result

def test_get_test_result_normal():
    lab_orders = {
        "ORD001": {
            "results": {
                "Blood Glucose": "90 mg/dL",
                "Cholesterol": "200 mg/dL"
            }
        }
    }
    assert get_test_result(lab_orders, "ORD001", "Blood Glucose") == "90 mg/dL"
    assert get_test_result(lab_orders, "ORD001", "Cholesterol") == "200 mg/dL"

def test_get_test_result_order_not_found():
    lab_orders = {
        "ORD001": {
            "results": {
                "Blood Glucose": "90 mg/dL"
            }
        }
    }
    assert get_test_result(lab_orders, "ORD999", "Blood Glucose") is None

def test_get_test_result_test_not_found():
    lab_orders = {
        "ORD001": {
            "results": {
                "Blood Glucose": "90 mg/dL"
            }
        }
    }
    assert get_test_result(lab_orders, "ORD001", "Nonexistent Test") is None

def test_get_test_result_empty_lab_orders():
    lab_orders = {}
    assert get_test_result(lab_orders, "ORD001", "Blood Glucose") is None

def test_get_test_result_empty_results_dict():
    lab_orders = {
        "ORD001": {
            "results": {}
        }
    }
    assert get_test_result(lab_orders, "ORD001", "Blood Glucose") is None

def test_get_test_result_none_values():
    lab_orders = {
        None: {
            "results": {
                None: "Inconclusive"
            }
        }
    }
    assert get_test_result(lab_orders, None, None) == "Inconclusive"
