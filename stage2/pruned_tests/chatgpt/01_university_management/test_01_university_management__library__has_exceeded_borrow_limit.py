from library import has_exceeded_borrow_limit
import asyncio
import inspect


def test_has_exceeded_borrow_limit_case_1():
    result = has_exceeded_borrow_limit(borrowed={'STU001': []}, student_id='STU001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_has_exceeded_borrow_limit_case_2():
    result = has_exceeded_borrow_limit(borrowed={}, student_id='STU001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_has_exceeded_borrow_limit_case_3():
    result = has_exceeded_borrow_limit(borrowed={'STU001': []}, student_id='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_has_exceeded_borrow_limit_case_4():
    result = has_exceeded_borrow_limit(borrowed={'STU001': []}, student_id='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_has_exceeded_borrow_limit_case_5():
    result = has_exceeded_borrow_limit(borrowed={'STU001': []}, student_id='STU001', max_books=10)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'
