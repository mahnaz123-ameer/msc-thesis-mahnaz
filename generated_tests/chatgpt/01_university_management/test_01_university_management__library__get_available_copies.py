from library import get_available_copies
import asyncio
import inspect


def test_get_available_copies_case_1():
    result = get_available_copies(catalog={'BOO001': {'copies': 10, 'borrowed': 10}}, book_id='BOO001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_get_available_copies_case_2():
    result = get_available_copies(catalog={}, book_id='BOO001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_get_available_copies_case_3():
    result = get_available_copies(catalog={'BOO001': {'copies': 10, 'borrowed': 10}}, book_id='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_get_available_copies_case_4():
    result = get_available_copies(catalog={'BOO001': {'copies': 10, 'borrowed': 10}}, book_id='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'
