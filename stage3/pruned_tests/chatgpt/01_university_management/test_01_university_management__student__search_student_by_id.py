from student import search_student_by_id
import asyncio
import inspect


def test_search_student_by_id_case_1():
    result = search_student_by_id(students={}, student_id='STU001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'NoneType'


def test_search_student_by_id_case_2():
    result = search_student_by_id(students={'__sample__': 1}, student_id='STU001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'NoneType'


def test_search_student_by_id_case_3():
    result = search_student_by_id(students={}, student_id='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'NoneType'


def test_search_student_by_id_case_4():
    result = search_student_by_id(students={}, student_id='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'NoneType'
