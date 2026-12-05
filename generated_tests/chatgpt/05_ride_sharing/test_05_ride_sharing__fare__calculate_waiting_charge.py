from fare import calculate_waiting_charge
import asyncio
import inspect


def test_calculate_waiting_charge_case_1():
    result = calculate_waiting_charge(wait_mins=10)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_calculate_waiting_charge_case_2():
    result = calculate_waiting_charge(wait_mins=0)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_calculate_waiting_charge_case_3():
    result = calculate_waiting_charge(wait_mins=1)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_calculate_waiting_charge_case_4():
    result = calculate_waiting_charge(wait_mins=100)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_calculate_waiting_charge_case_5():
    result = calculate_waiting_charge(wait_mins=-1)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'
