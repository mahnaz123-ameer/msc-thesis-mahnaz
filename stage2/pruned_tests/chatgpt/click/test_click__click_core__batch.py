from click.core import batch
import asyncio
import inspect


def test_batch_case_1():
    result = batch(iterable=[], batch_size=10)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'list'


def test_batch_case_2():
    result = batch(iterable=[1, 2, 3], batch_size=10)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'list'


def test_batch_case_3():
    result = batch(iterable=['a', 'b'], batch_size=10)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'list'


def test_batch_case_4():
    result = batch(iterable=[1], batch_size=10)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'list'


def test_batch_case_5():
    result = batch(iterable=[], batch_size=0)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'list'
