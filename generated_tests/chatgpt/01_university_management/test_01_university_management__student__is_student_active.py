from student import is_student_active
import asyncio
import inspect


def test_is_student_active_case_1():
    result = is_student_active(students={'STU001': {'active': 'sample'}}, student_id='STU001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'str'


def test_is_student_active_case_2():
    result = is_student_active(students={}, student_id='STU001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_student_active_case_3():
    result = is_student_active(students={'STU001': {'active': 'sample'}}, student_id='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_student_active_case_4():
    result = is_student_active(students={'STU001': {'active': 'sample'}}, student_id='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'
