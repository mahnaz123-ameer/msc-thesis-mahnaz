from fees import is_eligible_for_exam_on_fees
import asyncio
import inspect


def test_is_eligible_for_exam_on_fees_case_1():
    result = is_eligible_for_exam_on_fees(payments={'STU001': {'1': 10}}, student_id='STU001', semester=1, required_amount=1000)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_eligible_for_exam_on_fees_case_2():
    result = is_eligible_for_exam_on_fees(payments={}, student_id='STU001', semester=1, required_amount=1000)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_eligible_for_exam_on_fees_case_3():
    result = is_eligible_for_exam_on_fees(payments={'STU001': {'1': 10}}, student_id='', semester=1, required_amount=1000)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_eligible_for_exam_on_fees_case_4():
    result = is_eligible_for_exam_on_fees(payments={'STU001': {'1': 10}}, student_id='__missing__', semester=1, required_amount=1000)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_eligible_for_exam_on_fees_case_5():
    result = is_eligible_for_exam_on_fees(payments={'STU001': {'1': 10}}, student_id='STU001', semester=0, required_amount=1000)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'
