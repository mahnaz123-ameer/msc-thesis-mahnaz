from rider import calculate_loyalty_points_earned
import asyncio
import inspect


def test_calculate_loyalty_points_earned_case_1():
    result = calculate_loyalty_points_earned(fare=120)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_calculate_loyalty_points_earned_case_2():
    result = calculate_loyalty_points_earned(fare=0)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_calculate_loyalty_points_earned_case_3():
    result = calculate_loyalty_points_earned(fare=1)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_calculate_loyalty_points_earned_case_4():
    result = calculate_loyalty_points_earned(fare=10)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_calculate_loyalty_points_earned_case_5():
    result = calculate_loyalty_points_earned(fare=100)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'
