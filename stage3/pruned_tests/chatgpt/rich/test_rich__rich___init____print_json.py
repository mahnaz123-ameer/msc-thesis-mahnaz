from rich import print_json
import asyncio
import inspect


def test_print_json_case_1():
    result = print_json()
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'NoneType'


def test_print_json_case_2():
    result = print_json(json=None)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'NoneType'


def test_print_json_case_3():
    result = print_json(data={'name': 'apple', 'count': 1})
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'NoneType'


def test_print_json_case_4():
    result = print_json(data={'foo': '💩'})
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'NoneType'


def test_print_json_case_5():
    result = print_json(data=[False, True, None, 'foo'])
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'NoneType'
