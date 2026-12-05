from click.termui import unstyle
import asyncio
import inspect


def test_unstyle_case_1():
    result = unstyle(text='\x1b[?25lx y\x1b[?25h')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'str'


def test_unstyle_case_2():
    result = unstyle(text='hello world')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'str'


def test_unstyle_case_3():
    result = unstyle(text='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'str'


def test_unstyle_case_4():
    result = unstyle(text='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'str'
