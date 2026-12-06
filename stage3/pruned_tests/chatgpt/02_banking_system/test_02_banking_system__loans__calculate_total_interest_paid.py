from loans import calculate_total_interest_paid
import asyncio
import inspect


def test_calculate_total_interest_paid_case_1():
    result = calculate_total_interest_paid(principal=10000, emi=10, tenure_months=12)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'








