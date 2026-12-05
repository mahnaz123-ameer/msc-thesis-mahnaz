from seller import suspend_seller
import asyncio
import inspect


def test_suspend_seller_case_1():
    result = suspend_seller(sellers={'SEL001': {'active': False, 'suspension_reason': ''}}, seller_id='SEL001', reason='Requested by user')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'


def test_suspend_seller_case_2():
    result = suspend_seller(sellers={}, seller_id='SEL001', reason='Requested by user')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'


def test_suspend_seller_case_3():
    result = suspend_seller(sellers={'SEL001': {'active': False, 'suspension_reason': ''}}, seller_id='', reason='Requested by user')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'


def test_suspend_seller_case_4():
    result = suspend_seller(sellers={'SEL001': {'active': False, 'suspension_reason': ''}}, seller_id='__missing__', reason='Requested by user')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'


def test_suspend_seller_case_5():
    result = suspend_seller(sellers={'SEL001': {'active': False, 'suspension_reason': ''}}, seller_id='SEL001', reason='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'
