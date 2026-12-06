import pytest
from fees import record_payment


def test_first_payment_creates_entry():
    payments = {}
    assert record_payment(payments, "S1", 5000, "2024-1") == (True, "Payment recorded")
    assert payments == {"S1": {"2024-1": 5000}}


def test_payments_accumulate_same_semester():
    payments = {}
    record_payment(payments, "S1", 5000, "2024-1")
    record_payment(payments, "S1", 2500, "2024-1")
    assert payments["S1"]["2024-1"] == 7500


def test_different_semesters_tracked_separately():
    payments = {}
    record_payment(payments, "S1", 100, "2024-1")
    record_payment(payments, "S1", 200, "2024-2")
    assert payments["S1"] == {"2024-1": 100, "2024-2": 200}


def test_existing_student_new_semester():
    payments = {"S1": {"2023-2": 1000}}
    record_payment(payments, "S1", 500, "2024-1")
    assert payments["S1"] == {"2023-2": 1000, "2024-1": 500}


def test_multiple_students():
    payments = {}
    record_payment(payments, "S1", 100, "s")
    record_payment(payments, "S2", 200, "s")
    assert payments == {"S1": {"s": 100}, "S2": {"s": 200}}


def test_zero_amount_rejected():
    payments = {}
    assert record_payment(payments, "S1", 0, "2024-1") == (False, "Invalid payment amount")
    assert payments == {}


def test_negative_amount_rejected():
    payments = {"S1": {"2024-1": 100}}
    assert record_payment(payments, "S1", -50, "2024-1") == (False, "Invalid payment amount")
    assert payments["S1"]["2024-1"] == 100


def test_float_amount():
    payments = {}
    record_payment(payments, "S1", 0.01, "s")
    assert payments["S1"]["s"] == 0.01


def test_none_amount_raises_type_error():
    with pytest.raises(TypeError):
        record_payment({}, "S1", None, "s")


def test_string_amount_raises_type_error():
    with pytest.raises(TypeError):
        record_payment({}, "S1", "100", "s")


def test_none_payments_raises_type_error():
    with pytest.raises(TypeError):
        record_payment(None, "S1", 100, "s")


def test_unhashable_student_id_raises_type_error():
    with pytest.raises(TypeError):
        record_payment({}, ["S1"], 100, "s")
