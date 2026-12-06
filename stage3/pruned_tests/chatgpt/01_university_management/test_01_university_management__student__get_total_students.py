from student import get_total_students
import asyncio
import inspect


def test_get_total_students_case_1():
    result = get_total_students(students=[])
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_get_total_students_case_2():
    result = get_total_students(students=[1, 2, 3])
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_get_total_students_case_3():
    result = get_total_students(students=['a', 'b'])
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_get_total_students_case_4():
    result = get_total_students(students=[1])
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'
