import pytest
from lab import book_lab_test


def test_book_success():
    orders = {}
    result = book_lab_test(orders, "L1", "P1", "D1", ["CBC", "LFT"])
    assert result == (True, "Lab tests booked")
    assert orders["L1"] == {
        "patient_id": "P1",
        "doctor_id": "D1",
        "tests": ["CBC", "LFT"],
        "results": {},
        "status": "pending",
    }


def test_book_single_test():
    orders = {}
    assert book_lab_test(orders, "L1", "P1", "D1", ["CBC"])[0] is True
    assert orders["L1"]["tests"] == ["CBC"]


def test_book_multiple_orders():
    orders = {}
    book_lab_test(orders, "L1", "P1", "D1", ["CBC"])
    book_lab_test(orders, "L2", "P2", "D2", ["XRAY"])
    assert set(orders) == {"L1", "L2"}


def test_book_duplicate_order_id():
    orders = {}
    book_lab_test(orders, "L1", "P1", "D1", ["CBC"])
    result = book_lab_test(orders, "L1", "P2", "D2", ["LFT"])
    assert result == (False, "Order ID already exists")
    assert orders["L1"]["patient_id"] == "P1"


def test_book_empty_tests_list():
    orders = {}
    assert book_lab_test(orders, "L1", "P1", "D1", []) == (False, "No tests specified")
    assert orders == {}


def test_book_none_tests():
    orders = {}
    assert book_lab_test(orders, "L1", "P1", "D1", None) == (False, "No tests specified")
    assert orders == {}


def test_duplicate_checked_before_tests():
    orders = {"L1": {}}
    assert book_lab_test(orders, "L1", "P1", "D1", []) == (False, "Order ID already exists")


def test_book_results_dicts_are_independent():
    orders = {}
    book_lab_test(orders, "L1", "P1", "D1", ["CBC"])
    book_lab_test(orders, "L2", "P1", "D1", ["CBC"])
    orders["L1"]["results"]["CBC"] = 5
    assert orders["L2"]["results"] == {}


def test_book_status_is_pending():
    orders = {}
    book_lab_test(orders, "L1", "P1", "D1", ["CBC"])
    assert orders["L1"]["status"] == "pending"


def test_book_none_orders_raises():
    with pytest.raises(TypeError):
        book_lab_test(None, "L1", "P1", "D1", ["CBC"])
