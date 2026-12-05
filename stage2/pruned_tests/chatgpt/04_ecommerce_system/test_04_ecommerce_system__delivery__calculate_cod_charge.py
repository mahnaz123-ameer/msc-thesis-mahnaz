from delivery import calculate_cod_charge
import asyncio
import inspect


def test_calculate_cod_charge_case_1():
    result = calculate_cod_charge(order_total=10)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'float'


def test_calculate_cod_charge_case_2():
    result = calculate_cod_charge(order_total=0)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'NoneType'


def test_calculate_cod_charge_case_3():
    result = calculate_cod_charge(order_total=1)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'float'


def test_calculate_cod_charge_case_4():
    result = calculate_cod_charge(order_total=100)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'float'


def test_calculate_cod_charge_case_5():
    result = calculate_cod_charge(order_total=-1)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'NoneType'
