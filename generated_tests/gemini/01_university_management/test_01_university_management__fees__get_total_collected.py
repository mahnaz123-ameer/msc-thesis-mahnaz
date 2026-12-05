import pytest
from fees import get_total_collected


def test_normal_case():
    payments = {
        "student1": {"Fall2023": 1000, "Spring2024": 1200},
        "student2": {"Fall2023": 1500, "Spring2024": 1500},
        "student3": {"Fall2023": 2000},
    }
    assert get_total_collected(payments, "Fall2023") == 4500
    assert get_total_collected(payments, "Spring2024") == 2700


def test_semester_not_present():
    payments = {
        "student1": {"Fall2023": 1000},
        "student2": {"Fall2023": 1500},
    }
    assert get_total_collected(payments, "Spring2024") == 0


def test_empty_payments_dict():
    payments = {}
    assert get_total_collected(payments, "Fall2023") == 0


def test_student_with_empty_payments():
    payments = {
        "student1": {},
        "student2": {"Fall2023": 500},
    }
    assert get_total_collected(payments, "Fall2023") == 500


def test_zero_and_negative_amounts():
    payments = {
        "student1": {"Fall2023": 0},
        "student2": {"Fall2023": -200},
        "student3": {"Fall2023": 1000},
    }
    assert get_total_collected(payments, "Fall2023") == 800


def test_invalid_payments_structure_raises_error():
    # If payments is not a dictionary (e.g., a list or None), it should raise an appropriate exception.
    with pytest.raises((AttributeError, TypeError)):
        get_total_collected(None, "Fall2023")

    with pytest.raises((AttributeError, TypeError)):
        get_total_collected(["student1", "student2"], "Fall2023")
