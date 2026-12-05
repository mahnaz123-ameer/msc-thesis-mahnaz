import pytest
from fees import is_eligible_for_exam_on_fees


@pytest.fixture
def payments():
    return {
        "S1": {"Fall2024": 50000},
        "S2": {"Fall2024": 20000},
        "S3": {"Spring2025": 50000},
        "S4": {},
    }


def test_paid_more_than_required(payments):
    assert is_eligible_for_exam_on_fees(payments, "S1", "Fall2024", 40000) is True


def test_paid_exactly_required(payments):
    assert is_eligible_for_exam_on_fees(payments, "S1", "Fall2024", 50000) is True


def test_paid_less_than_required(payments):
    assert is_eligible_for_exam_on_fees(payments, "S2", "Fall2024", 40000) is False


def test_paid_one_below_required(payments):
    assert is_eligible_for_exam_on_fees(payments, "S1", "Fall2024", 50001) is False


def test_no_payment_for_semester(payments):
    assert is_eligible_for_exam_on_fees(payments, "S3", "Fall2024", 1) is False


def test_no_payment_for_semester_zero_required(payments):
    assert is_eligible_for_exam_on_fees(payments, "S3", "Fall2024", 0) is True


def test_student_with_empty_payments(payments):
    assert is_eligible_for_exam_on_fees(payments, "S4", "Fall2024", 100) is False


def test_unknown_student_returns_false(payments):
    assert is_eligible_for_exam_on_fees(payments, "S99", "Fall2024", 0) is False


def test_empty_payments_returns_false():
    assert is_eligible_for_exam_on_fees({}, "S1", "Fall2024", 0) is False


def test_float_amounts(payments):
    assert is_eligible_for_exam_on_fees({"S1": {"F": 99.99}}, "S1", "F", 100) is False


def test_none_required_amount_raises(payments):
    with pytest.raises(TypeError):
        is_eligible_for_exam_on_fees(payments, "S1", "Fall2024", None)


def test_none_payments_raises():
    with pytest.raises(TypeError):
        is_eligible_for_exam_on_fees(None, "S1", "Fall2024", 100)
