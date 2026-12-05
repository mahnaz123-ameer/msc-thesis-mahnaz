from inventory import get_total_reserved
import asyncio
import inspect


def test_get_total_reserved_case_1():
    result = get_total_reserved(reservations={'PRO001': {}}, product_id='PRO001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_get_total_reserved_case_2():
    result = get_total_reserved(reservations={}, product_id='PRO001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_get_total_reserved_case_3():
    result = get_total_reserved(reservations={'PRO001': {}}, product_id='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_get_total_reserved_case_4():
    result = get_total_reserved(reservations={'PRO001': {}}, product_id='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'
