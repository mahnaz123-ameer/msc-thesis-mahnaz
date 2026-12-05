from loans import is_loan_overdue
import asyncio
import inspect


def test_is_loan_overdue_case_1():
    result = is_loan_overdue(due_date=10, payment_date=10)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_loan_overdue_case_2():
    result = is_loan_overdue(due_date=0, payment_date=10)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_loan_overdue_case_3():
    result = is_loan_overdue(due_date=1, payment_date=10)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_loan_overdue_case_4():
    result = is_loan_overdue(due_date=100, payment_date=10)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_loan_overdue_case_5():
    result = is_loan_overdue(due_date=-1, payment_date=10)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'
