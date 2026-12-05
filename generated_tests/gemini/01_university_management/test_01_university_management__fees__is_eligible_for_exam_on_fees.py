import pytest
from fees import is_eligible_for_exam_on_fees


def test_student_eligible_exact_amount():
    payments = {
        "S101": {
            "Fall2023": 5000
        }
    }
    assert is_eligible_for_exam_on_fees(payments, "S101", "Fall2023", 5000) is True


def test_student_eligible_more_than_required():
    payments = {
        "S102": {
            "Spring2024": 6500
        }
    }
    assert is_eligible_for_exam_on_fees(payments, "S102", "Spring2024", 6000) is True


def test_student_not_eligible_insufficient_payment():
    payments = {
        "S103": {
            "Fall2023": 3000
        }
    }
    assert is_eligible_for_exam_on_fees(payments, "S103", "Fall2023", 5000) is False


def test_student_not_eligible_zero_payment():
    payments = {
        "S104": {
            "Fall2023": 0
        }
    }
    assert is_eligible_for_exam_on_fees(payments, "S104", "Fall2023", 1000) is False


def test_student_id_not_in_payments():
    payments = {
        "S101": {
            "Fall2023": 5000
        }
    }
    assert is_eligible_for_exam_on_fees(payments, "S999", "Fall2023", 5000) is False


def test_semester_not_in_student_payments():
    payments = {
        "S101": {
            "Fall2023": 5000
        }
    }
    assert is_eligible_for_exam_on_fees(payments, "S101", "Spring2024", 1000) is False


def test_empty_payments_dictionary():
    payments = {}
    assert is_eligible_for_exam_on_fees(payments, "S101", "Fall2023", 0) is False


def test_zero_required_amount_no_payments_recorded():
    payments = {
        "S101": {}
    }
    assert is_eligible_for_exam_on_fees(payments, "S101", "Fall2023", 0) is True
