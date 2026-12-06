from examination import cancel_exam
import asyncio
import inspect


def test_cancel_exam_case_1():
    result = cancel_exam(exams={}, exam_id='EXA001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'






