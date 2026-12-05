from library import get_total_borrowed
import asyncio
import inspect


def test_get_total_borrowed_case_1():
    result = get_total_borrowed(catalog={'CI001': {'borrowed': 10}})
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_get_total_borrowed_case_2():
    result = get_total_borrowed(catalog={})
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'
