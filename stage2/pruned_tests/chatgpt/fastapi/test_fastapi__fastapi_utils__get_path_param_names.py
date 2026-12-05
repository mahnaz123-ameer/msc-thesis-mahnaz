from fastapi.utils import get_path_param_names
import asyncio
import inspect


def test_get_path_param_names_case_1():
    result = get_path_param_names(path='/items/1')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'set'


def test_get_path_param_names_case_2():
    result = get_path_param_names(path='/')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'set'


def test_get_path_param_names_case_3():
    result = get_path_param_names(path='/tmp/example.txt')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'set'


def test_get_path_param_names_case_4():
    result = get_path_param_names(path='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'set'


def test_get_path_param_names_case_5():
    result = get_path_param_names(path='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'set'
