from library import is_book_available
import asyncio
import inspect


def test_is_book_available_case_1():
    result = is_book_available(catalog={'BOO001': {'copies': 10, 'borrowed': 10}}, book_id='BOO001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_book_available_case_2():
    result = is_book_available(catalog={}, book_id='BOO001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_book_available_case_3():
    result = is_book_available(catalog={'BOO001': {'copies': 10, 'borrowed': 10}}, book_id='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_book_available_case_4():
    result = is_book_available(catalog={'BOO001': {'copies': 10, 'borrowed': 10}}, book_id='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'
