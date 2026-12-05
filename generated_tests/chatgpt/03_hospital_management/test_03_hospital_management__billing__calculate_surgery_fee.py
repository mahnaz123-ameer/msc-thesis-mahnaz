from billing import calculate_surgery_fee
import asyncio
import inspect


def test_calculate_surgery_fee_case_1():
    result = calculate_surgery_fee(surgery_type='standard')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'NoneType'


def test_calculate_surgery_fee_case_2():
    result = calculate_surgery_fee(surgery_type='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'NoneType'


def test_calculate_surgery_fee_case_3():
    result = calculate_surgery_fee(surgery_type='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'NoneType'
