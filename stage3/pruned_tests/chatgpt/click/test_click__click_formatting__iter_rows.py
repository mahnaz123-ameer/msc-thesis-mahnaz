from click.formatting import iter_rows
import asyncio
import inspect


def test_iter_rows_case_1():
    result = iter_rows(rows=[], col_count=3)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'generator'


def test_iter_rows_case_2():
    result = iter_rows(rows=[1, 2, 3], col_count=3)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'generator'


def test_iter_rows_case_3():
    result = iter_rows(rows=['a', 'b'], col_count=3)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'generator'


def test_iter_rows_case_4():
    result = iter_rows(rows=[1], col_count=3)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'generator'


def test_iter_rows_case_5():
    result = iter_rows(rows=[], col_count=0)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'generator'
