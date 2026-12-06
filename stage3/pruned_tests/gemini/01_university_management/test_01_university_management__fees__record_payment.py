from fees import record_payment
import pytest


def test_record_payment_new_student_and_semester():
    payments = {}
    success, message = record_payment(payments, "S001", 1500.0, "Fall2023")

    assert success is True
    assert message == "Payment recorded"
    assert payments == {"S001": {"Fall2023": 1500.0}}


def test_record_payment_existing_student_new_semester():
    payments = {"S001": {"Fall2023": 1500.0}}
    success, message = record_payment(payments, "S001", 1200.0, "Spring2024")

    assert success is True
    assert message == "Payment recorded"
    assert payments == {
        "S001": {
            "Fall2023": 1500.0,
            "Spring2024": 1200.0,
        }
    }


def test_record_payment_accumulate_same_semester():
    payments = {"S001": {"Fall2023": 1000.0}}
    success, message = record_payment(payments, "S001", 500.0, "Fall2023")

    assert success is True
    assert message == "Payment recorded"
    assert payments == {"S001": {"Fall2023": 1500.0}}


def test_record_payment_zero_amount():
    payments = {}
    success, message = record_payment(payments, "S001", 0, "Fall2023")

    assert success is False
    assert message == "Invalid payment amount"
    assert payments == {}


def test_record_payment_negative_amount():
    payments = {}
    success, message = record_payment(payments, "S001", -200.0, "Fall2023")

    assert success is False
    assert message == "Invalid payment amount"
    assert payments == {}


def test_record_payment_integer_and_float_amounts():
    payments = {}
    success, message = record_payment(payments, "S002", 100, "Summer2023")
    assert success is True

    # Accumulate with float
    success, message = record_payment(payments, "S002", 50.5, "Summer2023")
    assert success is True

    assert payments == {"S002": {"Summer2023": 150.5}}
