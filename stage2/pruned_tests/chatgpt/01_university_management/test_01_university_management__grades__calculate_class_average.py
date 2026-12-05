from grades import calculate_class_average
import asyncio
import inspect


def test_calculate_class_average_case_1():
    result = calculate_class_average(marks_list=[10, 20, 10])
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'float'


def test_calculate_class_average_case_2():
    result = calculate_class_average(marks_list=[])
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'float'
