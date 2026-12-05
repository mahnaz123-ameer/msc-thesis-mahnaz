from rich.control import escape_control_codes
import asyncio
import inspect


def test_escape_control_codes_case_1():
    result = escape_control_codes(text='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'str'


def test_escape_control_codes_case_2():
    result = escape_control_codes(text='foo\rbar')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'str'


def test_escape_control_codes_case_3():
    result = escape_control_codes(text='Fear is the mind killer')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'str'


def test_escape_control_codes_case_4():
    result = escape_control_codes(text='hello world')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'str'


def test_escape_control_codes_case_5():
    result = escape_control_codes(text='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'str'
