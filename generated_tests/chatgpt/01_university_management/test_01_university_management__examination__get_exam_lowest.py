from examination import get_exam_lowest
import asyncio
import inspect


def test_get_exam_lowest_case_1():
    result = get_exam_lowest(exams={'EXA001': {'results': []}}, exam_id='EXA001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'NoneType'


def test_get_exam_lowest_case_2():
    result = get_exam_lowest(exams={}, exam_id='EXA001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'NoneType'


def test_get_exam_lowest_case_3():
    result = get_exam_lowest(exams={'EXA001': {'results': []}}, exam_id='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'NoneType'


def test_get_exam_lowest_case_4():
    result = get_exam_lowest(exams={'EXA001': {'results': []}}, exam_id='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'NoneType'
