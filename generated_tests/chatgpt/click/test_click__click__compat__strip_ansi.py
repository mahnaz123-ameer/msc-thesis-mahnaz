from click._compat import strip_ansi
import asyncio
import inspect


def test_strip_ansi_case_1():
    result = strip_ansi(value='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'str'


def test_strip_ansi_case_2():
    result = strip_ansi(value='[OPTIONS] CITY')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'str'


def test_strip_ansi_case_3():
    result = strip_ansi(value='\x1b[38;2;38;139;210m\x1b[1mUsage:\x1b[0m ')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'str'


def test_strip_ansi_case_4():
    result = strip_ansi(value='hello')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'str'


def test_strip_ansi_case_5():
    result = strip_ansi(value='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'str'
