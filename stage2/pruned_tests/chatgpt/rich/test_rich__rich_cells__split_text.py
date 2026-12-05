from rich.cells import split_text
import asyncio
import inspect


def test_split_text_case_1():
    result = split_text(text='', cell_position=-1)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'


def test_split_text_case_2():
    result = split_text(text='hello world', cell_position=-1)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'


def test_split_text_case_3():
    result = split_text(text='__missing__', cell_position=-1)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'


def test_split_text_case_4():
    result = split_text(text='', cell_position=1)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'


def test_split_text_case_5():
    result = split_text(text='', cell_position=0)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'
