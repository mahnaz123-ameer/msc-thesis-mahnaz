from library import get_borrowed_books
import asyncio
import inspect


def test_get_borrowed_books_case_1():
    result = get_borrowed_books(borrowed={}, student_id='STU001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'list'


def test_get_borrowed_books_case_2():
    result = get_borrowed_books(borrowed={'__sample__': 1}, student_id='STU001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'list'


def test_get_borrowed_books_case_3():
    result = get_borrowed_books(borrowed={}, student_id='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'list'


def test_get_borrowed_books_case_4():
    result = get_borrowed_books(borrowed={}, student_id='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'list'
