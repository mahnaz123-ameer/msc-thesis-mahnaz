from datetime import date, datetime

import pytest

from loans import is_loan_overdue


def test_payment_after_due_date_overdue():
    assert is_loan_overdue(date(2024, 1, 10), date(2024, 1, 11)) is True


def test_payment_before_due_date_not_overdue():
    assert is_loan_overdue(date(2024, 1, 10), date(2024, 1, 5)) is False


def test_payment_on_due_date_not_overdue():
    assert is_loan_overdue(date(2024, 1, 10), date(2024, 1, 10)) is False


def test_overdue_across_year_boundary():
    assert is_loan_overdue(date(2023, 12, 31), date(2024, 1, 1)) is True


def test_leap_day():
    assert is_loan_overdue(date(2024, 2, 28), date(2024, 2, 29)) is True


def test_datetime_one_second_late():
    due = datetime(2024, 5, 1, 23, 59, 59)
    paid = datetime(2024, 5, 2, 0, 0, 0)
    assert is_loan_overdue(due, paid) is True


def test_iso_strings_compare_lexicographically():
    assert is_loan_overdue("2024-01-10", "2024-01-15") is True
    assert is_loan_overdue("2024-01-10", "2024-01-09") is False


def test_integer_day_numbers():
    assert is_loan_overdue(30, 31) is True
    assert is_loan_overdue(30, 30) is False


def test_mixed_date_and_string_raises_type_error():
    with pytest.raises(TypeError):
        is_loan_overdue(date(2024, 1, 10), "2024-01-11")


def test_none_raises_type_error():
    with pytest.raises(TypeError):
        is_loan_overdue(None, date(2024, 1, 1))


def test_date_vs_datetime_raises_type_error():
    with pytest.raises(TypeError):
        is_loan_overdue(datetime(2024, 1, 1, 12), date(2024, 1, 2))
