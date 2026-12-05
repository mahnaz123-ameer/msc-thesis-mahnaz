from promotions import calculate_loyalty_points
import asyncio
import inspect


def test_calculate_loyalty_points_case_1():
    result = calculate_loyalty_points(order_total=10)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_calculate_loyalty_points_case_2():
    result = calculate_loyalty_points(order_total=0)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_calculate_loyalty_points_case_3():
    result = calculate_loyalty_points(order_total=1)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_calculate_loyalty_points_case_4():
    result = calculate_loyalty_points(order_total=100)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_calculate_loyalty_points_case_5():
    result = calculate_loyalty_points(order_total=-1)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'
