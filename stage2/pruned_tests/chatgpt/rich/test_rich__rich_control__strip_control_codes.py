from rich.control import strip_control_codes
import asyncio
import inspect


def test_strip_control_codes_case_1():
    result = strip_control_codes(text='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'str'


def test_strip_control_codes_case_2():
    result = strip_control_codes(text='foo\rbar')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'str'


def test_strip_control_codes_case_3():
    result = strip_control_codes(text='Fear is the mind killer')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'str'


def test_strip_control_codes_case_4():
    result = strip_control_codes(text='hello world')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'str'


def test_strip_control_codes_case_5():
    result = strip_control_codes(text='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'str'
