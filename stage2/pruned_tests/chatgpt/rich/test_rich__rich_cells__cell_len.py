from rich.cells import cell_len
import asyncio
import inspect


def test_cell_len_case_1():
    result = cell_len(text='1\u200d')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_cell_len_case_2():
    result = cell_len(text='1\u200d2')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_cell_len_case_3():
    result = cell_len(text='\U000f024d')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_cell_len_case_4():
    result = cell_len(text='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_cell_len_case_5():
    result = cell_len(text='hello world')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'
