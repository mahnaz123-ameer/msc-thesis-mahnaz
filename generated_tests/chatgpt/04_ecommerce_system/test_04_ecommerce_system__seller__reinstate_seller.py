from seller import reinstate_seller
import asyncio
import inspect


def test_reinstate_seller_case_1():
    result = reinstate_seller(sellers={'SEL001': {'active': True}}, seller_id='SEL001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'


def test_reinstate_seller_case_2():
    result = reinstate_seller(sellers={}, seller_id='SEL001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'


def test_reinstate_seller_case_3():
    result = reinstate_seller(sellers={'SEL001': {'active': True}}, seller_id='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'


def test_reinstate_seller_case_4():
    result = reinstate_seller(sellers={'SEL001': {'active': True}}, seller_id='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'
