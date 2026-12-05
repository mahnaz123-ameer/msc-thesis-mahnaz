import pytest
from lab import book_lab_test


def test_book_lab_test_success():
    lab_orders = {}
    ok, msg = book_lab_test(lab_orders, "O1", "P1", "D1", ["CBC", "Lipid Panel"])
    assert ok is True
    assert msg == "Lab tests booked"
    assert lab_orders["O1"] == {
        "patient_id": "P1",
        "doctor_id": "D1",
        "tests": ["CBC", "Lipid Panel"],
        "results": {},
        "status": "pending",
    }


def test_duplicate_order_id_rejected():
    existing = {
        "patient_id": "P1",
        "doctor_id": "D1",
        "tests": ["CBC"],
        "results": {},
        "status": "pending",
    }
    lab_orders = {"O1": existing}
    ok, msg = book_lab_test(lab_orders, "O1", "P2", "D2", ["X-Ray"])
    assert ok is False
    assert msg == "Order ID already exists"
    assert lab_orders["O1"] == existing


def test_empty_tests_list_rejected():
    lab_orders = {}
    ok, msg = book_lab_test(lab_orders, "O1", "P1", "D1", [])
    assert ok is False
    assert msg == "No tests specified"
    assert "O1" not in lab_orders


def test_none_tests_rejected():
    lab_orders = {}
    ok, msg = book_lab_test(lab_orders, "O1", "P1", "D1", None)
    assert ok is False
    assert msg == "No tests specified"
    assert "O1" not in lab_orders


def test_duplicate_order_checked_before_empty_tests():
    lab_orders = {"O1": {"tests": ["CBC"]}}
    ok, msg = book_lab_test(lab_orders, "O1", "P1", "D1", [])
    assert ok is False
    assert msg == "Order ID already exists"


def test_invalid_lab_orders_none_raises():
    with pytest.raises(TypeError):
        book_lab_test(None, "O1", "P1", "D1", ["CBC"])


def test_unhashable_order_id_raises():
    with pytest.raises(TypeError):
        book_lab_test({}, ["O1"], "P1", "D1", ["CBC"])
