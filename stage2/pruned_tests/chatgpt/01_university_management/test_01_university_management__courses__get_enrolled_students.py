from courses import get_enrolled_students
import asyncio
import inspect


def test_get_enrolled_students_case_1():
    result = get_enrolled_students(courses={'COU001': {'enrolled': 'sample'}}, course_id='COU001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'str'


def test_get_enrolled_students_case_2():
    result = get_enrolled_students(courses={}, course_id='COU001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'list'


def test_get_enrolled_students_case_3():
    result = get_enrolled_students(courses={'COU001': {'enrolled': 'sample'}}, course_id='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'list'


def test_get_enrolled_students_case_4():
    result = get_enrolled_students(courses={'COU001': {'enrolled': 'sample'}}, course_id='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'list'
