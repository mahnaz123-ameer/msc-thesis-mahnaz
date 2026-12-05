from billing import calculate_package_discount
import asyncio
import inspect


def test_calculate_package_discount_case_1():
    result = calculate_package_discount(bill=10, package_name='Alice')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'NoneType'


def test_calculate_package_discount_case_2():
    result = calculate_package_discount(bill=0, package_name='Alice')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'NoneType'


def test_calculate_package_discount_case_3():
    result = calculate_package_discount(bill=1, package_name='Alice')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'NoneType'


def test_calculate_package_discount_case_4():
    result = calculate_package_discount(bill=100, package_name='Alice')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'NoneType'


def test_calculate_package_discount_case_5():
    result = calculate_package_discount(bill=-1, package_name='Alice')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'NoneType'
