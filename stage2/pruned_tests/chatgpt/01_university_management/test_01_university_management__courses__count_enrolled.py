from courses import count_enrolled
import asyncio
import inspect


def test_count_enrolled_case_1():
    result = count_enrolled(courses={'COU001': {'enrolled': []}}, course_id='COU001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_count_enrolled_case_2():
    result = count_enrolled(courses={}, course_id='COU001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_count_enrolled_case_3():
    result = count_enrolled(courses={'COU001': {'enrolled': []}}, course_id='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_count_enrolled_case_4():
    result = count_enrolled(courses={'COU001': {'enrolled': []}}, course_id='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'
