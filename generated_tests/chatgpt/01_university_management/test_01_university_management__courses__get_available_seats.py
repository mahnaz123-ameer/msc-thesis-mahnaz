from courses import get_available_seats
import asyncio
import inspect


def test_get_available_seats_case_1():
    result = get_available_seats(courses={'COU001': {'max_students': 10, 'enrolled': []}}, course_id='COU001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_get_available_seats_case_2():
    result = get_available_seats(courses={}, course_id='COU001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_get_available_seats_case_3():
    result = get_available_seats(courses={'COU001': {'max_students': 10, 'enrolled': []}}, course_id='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_get_available_seats_case_4():
    result = get_available_seats(courses={'COU001': {'max_students': 10, 'enrolled': []}}, course_id='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'
