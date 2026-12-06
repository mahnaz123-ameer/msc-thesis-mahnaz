from loans import calculate_outstanding_balance
import asyncio
import inspect




def test_calculate_outstanding_balance_case_2():
    result = calculate_outstanding_balance(principal=0, payments_made=[10, 20, 10])
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'NoneType'


def test_calculate_outstanding_balance_case_3():
    result = calculate_outstanding_balance(principal=1, payments_made=[10, 20, 10])
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'




