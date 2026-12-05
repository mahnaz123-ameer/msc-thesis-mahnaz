from rich.pretty import pprint
import asyncio
import inspect


def test_pprint_case_1():
    result = pprint(_object=None)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'NoneType'


def test_pprint_case_2():
    result = pprint(_object=None, indent_guides=False)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'NoneType'


def test_pprint_case_3():
    result = pprint(_object=None, max_length=None)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'NoneType'


def test_pprint_case_4():
    result = pprint(_object=None, max_length=0)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'NoneType'


def test_pprint_case_5():
    result = pprint(_object=None, max_length=1)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'NoneType'
