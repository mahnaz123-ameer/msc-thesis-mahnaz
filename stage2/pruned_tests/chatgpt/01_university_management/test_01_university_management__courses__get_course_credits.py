from courses import get_course_credits
import asyncio
import inspect


def test_get_course_credits_case_1():
    result = get_course_credits(courses={'COU001': {'credits': 3}}, course_id='COU001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_get_course_credits_case_2():
    result = get_course_credits(courses={}, course_id='COU001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'NoneType'


def test_get_course_credits_case_3():
    result = get_course_credits(courses={'COU001': {'credits': 3}}, course_id='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'NoneType'


def test_get_course_credits_case_4():
    result = get_course_credits(courses={'COU001': {'credits': 3}}, course_id='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'NoneType'
