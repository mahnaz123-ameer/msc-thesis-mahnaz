from grades import is_eligible_for_scholarship
import asyncio
import inspect


def test_is_eligible_for_scholarship_case_1():
    result = is_eligible_for_scholarship(cgpa=3.5, attendance_percent=10)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_eligible_for_scholarship_case_2():
    result = is_eligible_for_scholarship(cgpa=0, attendance_percent=10)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_eligible_for_scholarship_case_3():
    result = is_eligible_for_scholarship(cgpa=1, attendance_percent=10)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_eligible_for_scholarship_case_4():
    result = is_eligible_for_scholarship(cgpa=10, attendance_percent=10)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_eligible_for_scholarship_case_5():
    result = is_eligible_for_scholarship(cgpa=100, attendance_percent=10)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'
