from fees import calculate_tuition_fee
import asyncio
import inspect


def test_calculate_tuition_fee_case_1():
    result = calculate_tuition_fee(credit_hours=8)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_calculate_tuition_fee_case_2():
    result = calculate_tuition_fee(credit_hours=0)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'






