from safety import is_driver_safe_to_operate
import asyncio
import inspect


def test_is_driver_safe_to_operate_case_1():
    result = is_driver_safe_to_operate(safety_score=85)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_driver_safe_to_operate_case_2():
    result = is_driver_safe_to_operate(safety_score=0)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_driver_safe_to_operate_case_3():
    result = is_driver_safe_to_operate(safety_score=1)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_driver_safe_to_operate_case_4():
    result = is_driver_safe_to_operate(safety_score=10)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_driver_safe_to_operate_case_5():
    result = is_driver_safe_to_operate(safety_score=100)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'
