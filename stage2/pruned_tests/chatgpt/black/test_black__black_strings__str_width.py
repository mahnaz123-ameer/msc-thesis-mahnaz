from black.strings import str_width
import asyncio
import inspect


def test_str_width_case_1():
    result = str_width(line_str='hello')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_str_width_case_2():
    result = str_width(line_str='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_str_width_case_3():
    result = str_width(line_str='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'
