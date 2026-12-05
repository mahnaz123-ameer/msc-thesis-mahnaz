from fraud import unflag_account
import asyncio
import inspect


def test_unflag_account_case_1():
    result = unflag_account(accounts={'ACC001': {'flagged': False}}, account_id='ACC001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'


def test_unflag_account_case_2():
    result = unflag_account(accounts={}, account_id='ACC001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'


def test_unflag_account_case_3():
    result = unflag_account(accounts={'ACC001': {'flagged': False}}, account_id='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'


def test_unflag_account_case_4():
    result = unflag_account(accounts={'ACC001': {'flagged': False}}, account_id='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'
