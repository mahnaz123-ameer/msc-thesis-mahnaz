import pytest
from lab import record_test_result


def _orders():
    return {"L1": {"tests": ["CBC", "TSH"], "results": {}, "status": "pending"}}


def test_record_normal_result():
    orders = _orders()
    assert record_test_result(orders, "L1", "CBC", 5, "g/dL", (4, 6)) == (True, "Result recorded")
    assert orders["L1"]["results"]["CBC"] == {
        "value": 5, "unit": "g/dL", "reference_range": (4, 6), "is_normal": True,
    }


def test_record_abnormal_high_result():
    orders = _orders()
    record_test_result(orders, "L1", "TSH", 10, "mIU/L", (0.5, 4.5))
    assert orders["L1"]["results"]["TSH"]["is_normal"] is False


def test_record_abnormal_low_result():
    orders = _orders()
    record_test_result(orders, "L1", "CBC", 2, "g/dL", (4, 6))
    assert orders["L1"]["results"]["CBC"]["is_normal"] is False


def test_record_boundary_values_are_normal():
    orders = _orders()
    record_test_result(orders, "L1", "CBC", 4, "g/dL", (4, 6))
    record_test_result(orders, "L1", "TSH", 6, "g/dL", (4, 6))
    assert orders["L1"]["results"]["CBC"]["is_normal"] is True
    assert orders["L1"]["results"]["TSH"]["is_normal"] is True


def test_record_invalid_range_gives_none_is_normal():
    orders = _orders()
    assert record_test_result(orders, "L1", "CBC", 5, "g/dL", None)[0] is True
    assert orders["L1"]["results"]["CBC"]["is_normal"] is None


def test_record_wrong_length_range_gives_none():
    orders = _orders()
    record_test_result(orders, "L1", "CBC", 5, "g/dL", (1, 2, 3))
    assert orders["L1"]["results"]["CBC"]["is_normal"] is None


def test_record_overwrites_previous_result():
    orders = _orders()
    record_test_result(orders, "L1", "CBC", 2, "g/dL", (4, 6))
    record_test_result(orders, "L1", "CBC", 5, "g/dL", (4, 6))
    assert orders["L1"]["results"]["CBC"]["value"] == 5
    assert orders["L1"]["results"]["CBC"]["is_normal"] is True


def test_record_does_not_change_status():
    orders = _orders()
    record_test_result(orders, "L1", "CBC", 5, "g/dL", (4, 6))
    assert orders["L1"]["status"] == "pending"


def test_record_order_not_found():
    orders = _orders()
    assert record_test_result(orders, "L2", "CBC", 5, "g/dL", (4, 6)) == (False, "Order not found")


def test_record_test_not_in_order():
    orders = _orders()
    assert record_test_result(orders, "L1", "MRI", 5, "u", (4, 6)) == (False, "Test not in order")
    assert orders["L1"]["results"] == {}


def test_record_empty_orders():
    assert record_test_result({}, "L1", "CBC", 5, "g/dL", (4, 6)) == (False, "Order not found")


def test_record_non_numeric_value_raises():
    orders = _orders()
    with pytest.raises(TypeError):
        record_test_result(orders, "L1", "CBC", "high", "g/dL", (4, 6))
