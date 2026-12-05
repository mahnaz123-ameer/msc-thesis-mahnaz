from rich._timer import timer
import asyncio
import inspect


def test_timer_case_1():
    result = timer()
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == '_GeneratorContextManager'


def test_timer_case_2():
    result = timer(subject='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == '_GeneratorContextManager'


def test_timer_case_3():
    result = timer(subject='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == '_GeneratorContextManager'
