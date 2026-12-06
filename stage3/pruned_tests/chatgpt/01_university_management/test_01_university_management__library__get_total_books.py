from library import get_total_books
import asyncio
import inspect


def test_get_total_books_case_1():
    result = get_total_books(catalog=[])
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_get_total_books_case_2():
    result = get_total_books(catalog=[1, 2, 3])
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_get_total_books_case_3():
    result = get_total_books(catalog=['a', 'b'])
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_get_total_books_case_4():
    result = get_total_books(catalog=[1])
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'
