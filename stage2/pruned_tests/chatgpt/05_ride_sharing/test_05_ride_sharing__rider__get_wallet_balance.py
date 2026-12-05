from rider import get_wallet_balance
import asyncio
import inspect


def test_get_wallet_balance_case_1():
    result = get_wallet_balance(riders={'RID001': {'wallet_balance': 5000}}, rider_id='RID001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_get_wallet_balance_case_2():
    result = get_wallet_balance(riders={}, rider_id='RID001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'NoneType'


def test_get_wallet_balance_case_3():
    result = get_wallet_balance(riders={'RID001': {'wallet_balance': 5000}}, rider_id='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'NoneType'


def test_get_wallet_balance_case_4():
    result = get_wallet_balance(riders={'RID001': {'wallet_balance': 5000}}, rider_id='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'NoneType'
