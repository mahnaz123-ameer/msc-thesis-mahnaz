from rich.jupyter import display
import asyncio
import inspect


def test_display_case_1():
    result = display(segments=[], text='hello world')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'NoneType'


def test_display_case_2():
    result = display(segments=[], text='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'NoneType'


def test_display_case_3():
    result = display(segments=[], text='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'NoneType'
