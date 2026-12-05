import pytest

from fees import is_eligible_for_exam_on_fees


def test_returns_false_when_student_has_no_payment_record():
    payments = {"student-2": {"2024-1": 500}}
    assert is_eligible_for_exam_on_fees(payments, "student-1", "2024-1", 100) is False


def test_returns_false_when_payments_is_empty():
    assert is_eligible_for_exam_on_fees({}, "student-1", "2024-1", 100) is False


def test_returns_true_when_paid_amount_exceeds_required_amount():
    payments = {"student-1": {"2024-1": 500}}
    assert is_eligible_for_exam_on_fees(payments, "student-1", "2024-1", 100) is True


def test_returns_true_when_paid_amount_equals_required_amount():
    payments = {"student-1": {"2024-1": 250}}
    assert is_eligible_for_exam_on_fees(payments, "student-1", "2024-1", 250) is True


def test_returns_false_when_paid_amount_is_less_than_required_amount():
    payments = {"student-1": {"2024-1": 99}}
    assert is_eligible_for_exam_on_fees(payments, "student-1", "2024-1", 100) is False


def test_returns_false_when_requested_semester_is_missing_and_required_amount_is_positive():
    payments = {"student-1": {"2024-2": 500}}
    assert is_eligible_for_exam_on_fees(payments, "student-1", "2024-1", 100) is False


def test_returns_true_when_requested_semester_is_missing_and_required_amount_is_zero():
    payments = {"student-1": {"2024-2": 500}}
    assert is_eligible_for_exam_on_fees(payments, "student-1", "2024-1", 0) is True


def test_returns_false_when_student_has_no_semester_records():
    payments = {"student-1": {}}
    assert is_eligible_for_exam_on_fees(payments, "student-1", "2024-1", 1) is False


def test_returns_true_when_paid_amount_is_zero_and_required_amount_is_zero():
    payments = {"student-1": {"2024-1": 0}}
    assert is_eligible_for_exam_on_fees(payments, "student-1", "2024-1", 0) is True


def test_returns_false_when_paid_amount_is_zero_and_required_amount_is_positive():
    payments = {"student-1": {"2024-1": 0}}
    assert is_eligible_for_exam_on_fees(payments, "student-1", "2024-1", 1) is False


def test_returns_false_when_paid_amount_is_negative_and_required_amount_is_zero():
    payments = {"student-1": {"2024-1": -1}}
    assert is_eligible_for_exam_on_fees(payments, "student-1", "2024-1", 0) is False


def test_only_counts_payment_for_requested_semester():
    payments = {
        "student-1": {
            "2024-1": 1000,
            "2024-2": 50,
        }
    }
    assert is_eligible_for_exam_on_fees(payments, "student-1", "2024-2", 100) is False


def test_only_counts_payment_for_requested_student():
    payments = {
        "student-1": {"2024-1": 50},
        "student-2": {"2024-1": 1000},
    }
    assert is_eligible_for_exam_on_fees(payments, "student-1", "2024-1", 100) is False


def test_handles_large_amounts():
    payments = {"student-1": {"2024-1": 10**18}}
    assert is_eligible_for_exam_on_fees(payments, "student-1", "2024-1", 10**18) is True


def test_handles_floating_point_amounts():
    payments = {"student-1": {"2024-1": 1250.75}}
    assert is_eligible_for_exam_on_fees(payments, "student-1", "2024-1", 1250.75) is True


def test_does_not_modify_payments():
    payments = {"student-1": {"2024-1": 500}}
    expected_payments = {"student-1": {"2024-1": 500}}

    is_eligible_for_exam_on_fees(payments, "student-1", "2024-1", 100)

    assert payments == expected_payments


def test_raises_type_error_when_payments_is_none():
    with pytest.raises(TypeError):
        is_eligible_for_exam_on_fees(None, "student-1", "2024-1", 100)


def test_raises_type_error_when_required_amount_is_none():
    payments = {"student-1": {"2024-1": 100}}
    with pytest.raises(TypeError):
        is_eligible_for_exam_on_fees(payments, "student-1", "2024-1", None)


def test_raises_type_error_when_required_amount_is_not_numeric():
    payments = {"student-1": {"2024-1": 100}}
    with pytest.raises(TypeError):
        is_eligible_for_exam_on_fees(payments, "student-1", "2024-1", "100")


def test_raises_type_error_when_student_id_is_unhashable():
    payments = {"student-1": {"2024-1": 100}}
    with pytest.raises(TypeError):
        is_eligible_for_exam_on_fees(payments, [], "2024-1", 100)
