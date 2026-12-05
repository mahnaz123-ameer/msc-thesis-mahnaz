from library import get_most_borrowed_books
import asyncio
import inspect


def test_get_most_borrowed_books_case_1():
    result = get_most_borrowed_books(catalog={})
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'list'


def test_get_most_borrowed_books_case_2():
    result = get_most_borrowed_books(catalog={}, top_n=0)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'list'


def test_get_most_borrowed_books_case_3():
    result = get_most_borrowed_books(catalog={}, top_n=1)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'list'


def test_get_most_borrowed_books_case_4():
    result = get_most_borrowed_books(catalog={}, top_n=10)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'list'


def test_get_most_borrowed_books_case_5():
    result = get_most_borrowed_books(catalog={}, top_n=100)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'list'
