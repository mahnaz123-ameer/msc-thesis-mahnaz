from examination import calculate_exam_average
import asyncio
import inspect


def test_calculate_exam_average_case_1():
    result = calculate_exam_average(exams={'EXA001': {'results': []}}, exam_id='EXA001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'float'


def test_calculate_exam_average_case_2():
    result = calculate_exam_average(exams={}, exam_id='EXA001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'float'


def test_calculate_exam_average_case_3():
    result = calculate_exam_average(exams={'EXA001': {'results': []}}, exam_id='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'float'


def test_calculate_exam_average_case_4():
    result = calculate_exam_average(exams={'EXA001': {'results': []}}, exam_id='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'float'
