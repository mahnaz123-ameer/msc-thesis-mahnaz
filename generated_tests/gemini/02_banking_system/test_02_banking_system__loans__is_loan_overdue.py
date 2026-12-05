import pytest
from datetime import date
from loans import is_loan_overdue


def test_payment_after_due_date_is_overdue():
    """Normal case: payment date is after the due date."""
    due_date = date(2023, 10, 1)
    payment_date = date(2023, 10, 5)
    assert is_loan_overdue(due_date, payment_date) is True


def test_payment_on_due_date_is_not_overdue():
    """Edge case: payment date is exactly the same as the due date."""
    due_date = date(2023, 10, 1)
    payment_date = date(2023, 10, 1)
    assert is_loan_overdue(due_date, payment_date) is False


def test_payment_before_due_date_is_not_overdue():
    """Normal case: payment date is before the due date."""
    due_date = date(2023, 10, 5)
    payment_date = date(2023, 10, 1)
    assert is_loan_overdue(due_date, payment_date) is False


def test_invalid_input_types_raise_type_error():
    """Invalid input: comparing incompatible types (e.g., date and string) should raise TypeError."""
    due_date = date(2023, 10, 1)
    payment_date = "2023-10-05"
    
    with pytest.raises(TypeError):
        is_loan_overdue(due_date, payment_date)
