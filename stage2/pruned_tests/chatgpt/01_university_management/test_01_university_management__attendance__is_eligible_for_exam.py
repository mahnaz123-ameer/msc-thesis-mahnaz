from attendance import is_eligible_for_exam
import asyncio
import inspect


def test_is_eligible_for_exam_case_1():
    result = is_eligible_for_exam(records={'STU001': {'COU001': {'key1': 'present'}}}, student_id='STU001', course_id='COU001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_eligible_for_exam_case_2():
    result = is_eligible_for_exam(records={}, student_id='STU001', course_id='COU001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_eligible_for_exam_case_3():
    result = is_eligible_for_exam(records={'STU001': {'COU001': {'key1': 'present'}}}, student_id='', course_id='COU001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_eligible_for_exam_case_4():
    result = is_eligible_for_exam(records={'STU001': {'COU001': {'key1': 'present'}}}, student_id='__missing__', course_id='COU001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_eligible_for_exam_case_5():
    result = is_eligible_for_exam(records={'STU001': {'COU001': {'key1': 'present'}}}, student_id='STU001', course_id='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'
