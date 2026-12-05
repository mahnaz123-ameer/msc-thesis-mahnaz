from student import is_student_registered
import asyncio
import inspect


def test_is_student_registered_case_1():
    result = is_student_registered(students=[], student_id='STU001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_student_registered_case_2():
    result = is_student_registered(students=[1, 2, 3], student_id='STU001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_student_registered_case_3():
    result = is_student_registered(students=['a', 'b'], student_id='STU001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_student_registered_case_4():
    result = is_student_registered(students=[1], student_id='STU001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_student_registered_case_5():
    result = is_student_registered(students=[], student_id='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'
