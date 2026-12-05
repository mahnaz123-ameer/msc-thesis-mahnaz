from grades import get_highest_marks
import asyncio
import inspect


def test_get_highest_marks_case_1():
    result = get_highest_marks(marks_list=[])
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'NoneType'


def test_get_highest_marks_case_2():
    result = get_highest_marks(marks_list=[1, 2, 3])
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_get_highest_marks_case_3():
    result = get_highest_marks(marks_list=['a', 'b'])
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'str'


def test_get_highest_marks_case_4():
    result = get_highest_marks(marks_list=[1])
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'
