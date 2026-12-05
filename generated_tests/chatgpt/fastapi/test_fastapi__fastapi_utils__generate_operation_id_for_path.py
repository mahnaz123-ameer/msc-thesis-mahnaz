from fastapi.utils import generate_operation_id_for_path
import asyncio
import inspect


def test_generate_operation_id_for_path_case_1():
    result = generate_operation_id_for_path(name='Alice', path='/items/1', method='card')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'str'


def test_generate_operation_id_for_path_case_2():
    result = generate_operation_id_for_path(name='', path='/items/1', method='card')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'str'


def test_generate_operation_id_for_path_case_3():
    result = generate_operation_id_for_path(name='__missing__', path='/items/1', method='card')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'str'


def test_generate_operation_id_for_path_case_4():
    result = generate_operation_id_for_path(name='Alice', path='/', method='card')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'str'


def test_generate_operation_id_for_path_case_5():
    result = generate_operation_id_for_path(name='Alice', path='/tmp/example.txt', method='card')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'str'
