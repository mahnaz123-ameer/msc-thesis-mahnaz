from black.trans import is_valid_index_factory
import asyncio
import inspect


def test_is_valid_index_factory_case_1():
    result = is_valid_index_factory(seq=[])
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'function'


def test_is_valid_index_factory_case_2():
    result = is_valid_index_factory(seq=[1, 2, 3])
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'function'


def test_is_valid_index_factory_case_3():
    result = is_valid_index_factory(seq=['a', 'b'])
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'function'


def test_is_valid_index_factory_case_4():
    result = is_valid_index_factory(seq=[1])
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'function'
