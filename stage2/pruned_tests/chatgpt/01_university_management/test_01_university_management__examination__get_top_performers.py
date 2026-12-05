from examination import get_top_performers
import asyncio
import inspect


def test_get_top_performers_case_1():
    result = get_top_performers(exams={'EXA001': {'results': []}}, exam_id='EXA001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'list'


def test_get_top_performers_case_2():
    result = get_top_performers(exams={}, exam_id='EXA001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'list'


def test_get_top_performers_case_3():
    result = get_top_performers(exams={'EXA001': {'results': []}}, exam_id='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'list'


def test_get_top_performers_case_4():
    result = get_top_performers(exams={'EXA001': {'results': []}}, exam_id='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'list'


def test_get_top_performers_case_5():
    result = get_top_performers(exams={'EXA001': {'results': []}}, exam_id='EXA001', top_n=0)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'list'
