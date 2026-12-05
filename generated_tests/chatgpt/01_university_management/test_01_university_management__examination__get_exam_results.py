from examination import get_exam_results
import asyncio
import inspect


def test_get_exam_results_case_1():
    result = get_exam_results(exams={'EXA001': {'results': []}}, exam_id='EXA001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'list'


def test_get_exam_results_case_2():
    result = get_exam_results(exams={}, exam_id='EXA001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'dict'


def test_get_exam_results_case_3():
    result = get_exam_results(exams={'EXA001': {'results': []}}, exam_id='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'dict'


def test_get_exam_results_case_4():
    result = get_exam_results(exams={'EXA001': {'results': []}}, exam_id='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'dict'
