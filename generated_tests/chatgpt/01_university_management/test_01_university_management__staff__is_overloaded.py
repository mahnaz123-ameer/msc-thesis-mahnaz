from staff import is_overloaded
import asyncio
import inspect


def test_is_overloaded_case_1():
    result = is_overloaded(workload=10)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_overloaded_case_2():
    result = is_overloaded(workload=0)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_overloaded_case_3():
    result = is_overloaded(workload=1)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_overloaded_case_4():
    result = is_overloaded(workload=100)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_overloaded_case_5():
    result = is_overloaded(workload=-1)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'
