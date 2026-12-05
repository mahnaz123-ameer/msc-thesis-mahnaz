from fare import is_surge_active
import asyncio
import inspect


def test_is_surge_active_case_1():
    result = is_surge_active(surge_multiplier=10)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_surge_active_case_2():
    result = is_surge_active(surge_multiplier=0)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_surge_active_case_3():
    result = is_surge_active(surge_multiplier=1)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_surge_active_case_4():
    result = is_surge_active(surge_multiplier=100)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_surge_active_case_5():
    result = is_surge_active(surge_multiplier=-1)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'
