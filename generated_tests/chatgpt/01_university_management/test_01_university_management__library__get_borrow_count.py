from library import get_borrow_count
import asyncio
import inspect


def test_get_borrow_count_case_1():
    result = get_borrow_count(borrowed={'STU001': []}, student_id='STU001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_get_borrow_count_case_2():
    result = get_borrow_count(borrowed={}, student_id='STU001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_get_borrow_count_case_3():
    result = get_borrow_count(borrowed={'STU001': []}, student_id='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_get_borrow_count_case_4():
    result = get_borrow_count(borrowed={'STU001': []}, student_id='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'
