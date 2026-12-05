from grades import calculate_pass_rate
import asyncio
import inspect


def test_calculate_pass_rate_case_1():
    result = calculate_pass_rate(marks_list=[10, 20, 10])
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'float'


def test_calculate_pass_rate_case_2():
    result = calculate_pass_rate(marks_list=[])
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'float'
