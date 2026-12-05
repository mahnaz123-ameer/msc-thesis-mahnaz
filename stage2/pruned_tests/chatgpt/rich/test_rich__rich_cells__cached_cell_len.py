from rich.cells import cached_cell_len
import asyncio
import inspect


def test_cached_cell_len_case_1():
    result = cached_cell_len(text='hello world')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_cached_cell_len_case_2():
    result = cached_cell_len(text='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_cached_cell_len_case_3():
    result = cached_cell_len(text='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_cached_cell_len_case_4():
    result = cached_cell_len(text='hello world', unicode_version='1.0.0')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_cached_cell_len_case_5():
    result = cached_cell_len(text='hello world', unicode_version='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'
