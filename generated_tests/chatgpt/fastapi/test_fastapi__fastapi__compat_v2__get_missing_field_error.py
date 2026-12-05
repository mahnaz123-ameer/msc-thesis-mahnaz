from fastapi._compat.v2 import get_missing_field_error
import asyncio
import inspect


def test_get_missing_field_error_case_1():
    result = get_missing_field_error(loc=[])
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'dict'


def test_get_missing_field_error_case_2():
    result = get_missing_field_error(loc=[1, 2, 3])
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'dict'


def test_get_missing_field_error_case_3():
    result = get_missing_field_error(loc=['a', 'b'])
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'dict'


def test_get_missing_field_error_case_4():
    result = get_missing_field_error(loc=[1])
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'dict'
