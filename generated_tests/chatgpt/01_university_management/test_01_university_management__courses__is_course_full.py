from courses import is_course_full
import asyncio
import inspect


def test_is_course_full_case_1():
    result = is_course_full(courses={'COU001': {'max_students': 10, 'enrolled': []}}, course_id='COU001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_course_full_case_2():
    result = is_course_full(courses={}, course_id='COU001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_course_full_case_3():
    result = is_course_full(courses={'COU001': {'max_students': 10, 'enrolled': []}}, course_id='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_course_full_case_4():
    result = is_course_full(courses={'COU001': {'max_students': 10, 'enrolled': []}}, course_id='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'
