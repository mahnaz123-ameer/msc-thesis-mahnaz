from grades import is_second_class
import asyncio
import inspect


def test_is_second_class_case_1():
    result = is_second_class(cgpa=3.5)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_second_class_case_2():
    result = is_second_class(cgpa=0)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_second_class_case_3():
    result = is_second_class(cgpa=1)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_second_class_case_4():
    result = is_second_class(cgpa=10)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_second_class_case_5():
    result = is_second_class(cgpa=100)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'
