from courses import has_time_conflict
import asyncio
import inspect


def test_has_time_conflict_case_1():
    result = has_time_conflict(schedule={}, course_id_1='sample', course_id_2='sample')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_has_time_conflict_case_2():
    result = has_time_conflict(schedule={'__sample__': 1}, course_id_1='sample', course_id_2='sample')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_has_time_conflict_case_3():
    result = has_time_conflict(schedule={}, course_id_1='', course_id_2='sample')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_has_time_conflict_case_4():
    result = has_time_conflict(schedule={}, course_id_1='__missing__', course_id_2='sample')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_has_time_conflict_case_5():
    result = has_time_conflict(schedule={}, course_id_1='sample', course_id_2='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'
