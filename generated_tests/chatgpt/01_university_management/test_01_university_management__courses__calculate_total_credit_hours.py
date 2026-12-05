from courses import calculate_total_credit_hours
import asyncio
import inspect


def test_calculate_total_credit_hours_case_1():
    result = calculate_total_credit_hours(courses={'COU001': {'enrolled': [], 'credits': 3}}, student_id='STU001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_calculate_total_credit_hours_case_2():
    result = calculate_total_credit_hours(courses={}, student_id='STU001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_calculate_total_credit_hours_case_3():
    result = calculate_total_credit_hours(courses={'COU001': {'enrolled': [], 'credits': 3}}, student_id='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_calculate_total_credit_hours_case_4():
    result = calculate_total_credit_hours(courses={'COU001': {'enrolled': [], 'credits': 3}}, student_id='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'
