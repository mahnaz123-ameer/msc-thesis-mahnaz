import pytest
from lab import record_test_result


def test_record_test_result_normal():
    orders = {"ORD1": {"tests": ["CBC", "Glucose"], "results": {}}}
    ok, msg = record_test_result(orders, "ORD1", "Glucose", 90, "mg/dL", (70, 100))
    assert ok is True
    assert msg == "Result recorded"
    assert orders["ORD1"]["results"]["Glucose"] == {
        "value": 90,
        "unit": "mg/dL",
        "reference_range": (70, 100),
        "is_normal": True,
    }


def test_record_test_result_abnormal_low_and_high():
    orders = {"ORD1": {"tests": ["Glucose", "Sodium"], "results": {}}}
    ok1, _ = record_test_result(orders, "ORD1", "Glucose", 50, "mg/dL", (70, 100))
    ok2, _ = record_test_result(orders, "ORD1", "Sodium", 150, "mEq/L", (135, 145))
    assert ok1 is True
    assert ok2 is True
    assert orders["ORD1"]["results"]["Glucose"]["is_normal"] is False
    assert orders["ORD1"]["results"]["Sodium"]["is_normal"] is False


def test_record_test_result_boundary_values():
    orders = {"ORD1": {"tests": ["Low", "High"], "results": {}}}
    record_test_result(orders, "ORD1", "Low", 70, "mg/dL", (70, 100))
    record_test_result(orders, "ORD1", "High", 100, "mg/dL", (70, 100))
    assert orders["ORD1"]["results"]["Low"]["is_normal"] is True
    assert orders["ORD1"]["results"]["High"]["is_normal"] is True


def test_record_test_result_overwrite_existing():
    orders = {
        "ORD1": {
            "tests": ["CBC"],
            "results": {"CBC": {"value": 10, "unit": "g/dL", "reference_range": (12, 16), "is_normal": False}},
        }
    }
    ok, msg = record_test_result(orders, "ORD1", "CBC", 14, "g/dL", (12, 16))
    assert ok is True
    assert msg == "Result recorded"
    assert orders["ORD1"]["results"]["CBC"]["value"] == 14
    assert orders["ORD1"]["results"]["CBC"]["is_normal"] is True


def test_record_test_result_invalid_reference_range():
    orders = {"ORD1": {"tests": ["CBC", "BMP"], "results": {}}}
    ok1, _ = record_test_result(orders, "ORD1", "CBC", 14, "g/dL", None)
    ok2, _ = record_test_result(orders, "ORD1", "BMP", 100, "mg/dL", (70,))
    assert ok1 is True
    assert ok2 is True
    assert orders["ORD1"]["results"]["CBC"]["is_normal"] is None
    assert orders["ORD1"]["results"]["BMP"]["is_normal"] is None


def test_record_test_result_order_not_found():
    orders = {"ORD1": {"tests": ["CBC"], "results": {}}}
    ok, msg = record_test_result(orders, "ORD2", "CBC", 14, "g/dL", (12, 16))
    assert ok is False
    assert msg == "Order not found"


def test_record_test_result_test_not_in_order():
    orders = {"ORD1": {"tests": ["CBC"], "results": {}}}
    ok, msg = record_test_result(orders, "ORD1", "Lipid", 180, "mg/dL", (0, 200))
    assert ok is False
    assert msg == "Test not in order"
    assert "Lipid" not in orders["ORD1"]["results"]
