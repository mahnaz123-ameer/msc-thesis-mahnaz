from loans import get_loan_summary
import asyncio
import inspect


def test_get_loan_summary_case_1():
    result = get_loan_summary(principal=10000, annual_rate=5.5, tenure_months=12)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'dict'


def test_get_loan_summary_case_2():
    result = get_loan_summary(principal=0, annual_rate=5.5, tenure_months=12)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'NoneType'


def test_get_loan_summary_case_3():
    result = get_loan_summary(principal=1, annual_rate=5.5, tenure_months=12)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'dict'


def test_get_loan_summary_case_4():
    result = get_loan_summary(principal=10, annual_rate=5.5, tenure_months=12)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'dict'


def test_get_loan_summary_case_5():
    result = get_loan_summary(principal=100, annual_rate=5.5, tenure_months=12)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'dict'
