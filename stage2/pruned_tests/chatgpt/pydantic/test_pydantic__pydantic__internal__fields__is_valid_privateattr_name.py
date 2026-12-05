from pydantic._internal._fields import is_valid_privateattr_name
import asyncio
import inspect


def test_is_valid_privateattr_name_case_1():
    result = is_valid_privateattr_name(name='Alice')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_valid_privateattr_name_case_2():
    result = is_valid_privateattr_name(name='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_valid_privateattr_name_case_3():
    result = is_valid_privateattr_name(name='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'
