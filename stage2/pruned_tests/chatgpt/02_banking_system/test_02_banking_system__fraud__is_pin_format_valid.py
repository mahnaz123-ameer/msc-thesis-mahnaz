from fraud import is_pin_format_valid
import asyncio
import inspect


def test_is_pin_format_valid_case_1():
    result = is_pin_format_valid(pin='sample')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_pin_format_valid_case_2():
    result = is_pin_format_valid(pin='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_pin_format_valid_case_3():
    result = is_pin_format_valid(pin='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'
