from library import get_total_copies
import asyncio
import inspect


def test_get_total_copies_case_1():
    result = get_total_copies(catalog={'CI001': {'copies': 10}})
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_get_total_copies_case_2():
    result = get_total_copies(catalog={})
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'
