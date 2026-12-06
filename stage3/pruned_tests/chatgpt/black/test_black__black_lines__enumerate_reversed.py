from black.lines import enumerate_reversed
import asyncio
import inspect


def test_enumerate_reversed_case_1():
    result = enumerate_reversed(sequence=[])
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'generator'


def test_enumerate_reversed_case_2():
    result = enumerate_reversed(sequence=[1, 2, 3])
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'generator'


def test_enumerate_reversed_case_3():
    result = enumerate_reversed(sequence=['a', 'b'])
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'generator'


def test_enumerate_reversed_case_4():
    result = enumerate_reversed(sequence=[1])
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'generator'
