from cart import calculate_vat
import asyncio
import inspect


def test_calculate_vat_case_1():
    result = calculate_vat(subtotal=10)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'float'


def test_calculate_vat_case_2():
    result = calculate_vat(subtotal=0)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'float'


def test_calculate_vat_case_3():
    result = calculate_vat(subtotal=1)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'float'


def test_calculate_vat_case_4():
    result = calculate_vat(subtotal=100)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'float'


def test_calculate_vat_case_5():
    result = calculate_vat(subtotal=-1)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'NoneType'
