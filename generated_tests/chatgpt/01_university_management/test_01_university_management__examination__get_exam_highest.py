from examination import get_exam_highest
import asyncio
import inspect


def test_get_exam_highest_case_1():
    result = get_exam_highest(exams={'EXA001': {'results': []}}, exam_id='EXA001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'NoneType'


def test_get_exam_highest_case_2():
    result = get_exam_highest(exams={}, exam_id='EXA001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'NoneType'


def test_get_exam_highest_case_3():
    result = get_exam_highest(exams={'EXA001': {'results': []}}, exam_id='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'NoneType'


def test_get_exam_highest_case_4():
    result = get_exam_highest(exams={'EXA001': {'results': []}}, exam_id='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'NoneType'
