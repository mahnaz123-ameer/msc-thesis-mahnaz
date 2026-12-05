from rider import has_sufficient_balance
import asyncio
import inspect


def test_has_sufficient_balance_case_1():
    result = has_sufficient_balance(riders={'RID001': {'wallet_balance': 5000}}, rider_id='RID001', amount=1000)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_has_sufficient_balance_case_2():
    result = has_sufficient_balance(riders={}, rider_id='RID001', amount=1000)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_has_sufficient_balance_case_3():
    result = has_sufficient_balance(riders={'RID001': {'wallet_balance': 5000}}, rider_id='', amount=1000)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_has_sufficient_balance_case_4():
    result = has_sufficient_balance(riders={'RID001': {'wallet_balance': 5000}}, rider_id='__missing__', amount=1000)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_has_sufficient_balance_case_5():
    result = has_sufficient_balance(riders={'RID001': {'wallet_balance': 5000}}, rider_id='RID001', amount=0)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'
