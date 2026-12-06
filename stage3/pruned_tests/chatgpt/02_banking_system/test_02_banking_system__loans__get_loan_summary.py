from loans import get_loan_summary
import asyncio
import inspect


def test_get_loan_summary_case_1():
    result = get_loan_summary(principal=10000, annual_rate=5.5, tenure_months=12)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'dict'








