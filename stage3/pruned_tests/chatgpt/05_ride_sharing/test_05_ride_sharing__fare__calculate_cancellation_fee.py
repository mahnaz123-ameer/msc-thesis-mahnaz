from fare import calculate_cancellation_fee
import asyncio
import inspect


def test_calculate_cancellation_fee_case_1():
    result = calculate_cancellation_fee(fare=120)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_calculate_cancellation_fee_case_2():
    result = calculate_cancellation_fee(fare=0)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'






