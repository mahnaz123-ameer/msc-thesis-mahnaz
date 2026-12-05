from rich.pretty import pretty_repr
import asyncio
import inspect


def test_pretty_repr_case_1():
    result = pretty_repr(_object=[1])
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'str'


def test_pretty_repr_case_2():
    result = pretty_repr(_object={})
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'str'


def test_pretty_repr_case_3():
    result = pretty_repr(_object=[])
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'str'


def test_pretty_repr_case_4():
    result = pretty_repr(_object=['Hello world! 12345'])
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'str'


def test_pretty_repr_case_5():
    result = pretty_repr(_object=[1], max_width=100)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'str'
