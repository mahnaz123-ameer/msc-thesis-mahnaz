from student import remove_student
import asyncio
import inspect


def test_remove_student_case_1():
    result = remove_student(students={}, student_id='STU001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'


def test_remove_student_case_2():
    result = remove_student(students={}, student_id='STU001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'


def test_remove_student_case_3():
    result = remove_student(students={}, student_id='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'


def test_remove_student_case_4():
    result = remove_student(students={}, student_id='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'
