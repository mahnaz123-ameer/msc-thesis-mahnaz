from attr.setters import pipe
import asyncio
import inspect


def test_pipe_case_1():
    result = pipe()
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'function'


def test_pipe_case_2():
    result = pipe('hello')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'function'


def test_pipe_case_3():
    result = pipe('hello', 'world')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'function'


def test_pipe_case_4():
    result = pipe(1)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'function'
