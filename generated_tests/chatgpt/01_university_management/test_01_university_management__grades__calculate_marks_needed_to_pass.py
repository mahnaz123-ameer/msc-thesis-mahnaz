from grades import calculate_marks_needed_to_pass
import asyncio
import inspect


def test_calculate_marks_needed_to_pass_case_1():
    result = calculate_marks_needed_to_pass(current_marks=85, total_marks=85)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_calculate_marks_needed_to_pass_case_2():
    result = calculate_marks_needed_to_pass(current_marks=0, total_marks=85)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'float'


def test_calculate_marks_needed_to_pass_case_3():
    result = calculate_marks_needed_to_pass(current_marks=1, total_marks=85)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'float'


def test_calculate_marks_needed_to_pass_case_4():
    result = calculate_marks_needed_to_pass(current_marks=10, total_marks=85)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'float'


def test_calculate_marks_needed_to_pass_case_5():
    result = calculate_marks_needed_to_pass(current_marks=100, total_marks=85)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'
