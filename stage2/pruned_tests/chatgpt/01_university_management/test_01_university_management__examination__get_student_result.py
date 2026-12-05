from examination import get_student_result
import asyncio
import inspect


def test_get_student_result_case_1():
    result = get_student_result(exams={'EXA001': {'results': {}}}, exam_id='EXA001', student_id='STU001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'NoneType'


def test_get_student_result_case_2():
    result = get_student_result(exams={}, exam_id='EXA001', student_id='STU001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'NoneType'


def test_get_student_result_case_3():
    result = get_student_result(exams={'EXA001': {'results': {}}}, exam_id='', student_id='STU001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'NoneType'


def test_get_student_result_case_4():
    result = get_student_result(exams={'EXA001': {'results': {}}}, exam_id='__missing__', student_id='STU001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'NoneType'


def test_get_student_result_case_5():
    result = get_student_result(exams={'EXA001': {'results': {}}}, exam_id='EXA001', student_id='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'NoneType'
