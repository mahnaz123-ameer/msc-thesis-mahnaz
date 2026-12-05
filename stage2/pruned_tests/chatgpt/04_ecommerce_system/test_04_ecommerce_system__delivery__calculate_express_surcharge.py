from delivery import calculate_express_surcharge
import asyncio
import inspect


def test_calculate_express_surcharge_case_1():
    result = calculate_express_surcharge(base_charge=10)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'float'


def test_calculate_express_surcharge_case_2():
    result = calculate_express_surcharge(base_charge=0)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'float'


def test_calculate_express_surcharge_case_3():
    result = calculate_express_surcharge(base_charge=1)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'float'


def test_calculate_express_surcharge_case_4():
    result = calculate_express_surcharge(base_charge=100)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'float'


def test_calculate_express_surcharge_case_5():
    result = calculate_express_surcharge(base_charge=-1)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'NoneType'
