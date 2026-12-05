from staff import is_underloaded
import asyncio
import inspect


def test_is_underloaded_case_1():
    result = is_underloaded(workload=10)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_underloaded_case_2():
    result = is_underloaded(workload=0)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_underloaded_case_3():
    result = is_underloaded(workload=1)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_underloaded_case_4():
    result = is_underloaded(workload=100)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_underloaded_case_5():
    result = is_underloaded(workload=-1)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'
