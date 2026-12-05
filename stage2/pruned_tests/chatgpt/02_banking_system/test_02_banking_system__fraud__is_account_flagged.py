from fraud import is_account_flagged
import asyncio
import inspect


def test_is_account_flagged_case_1():
    result = is_account_flagged(accounts={'ACC001': {'flagged': True}}, account_id='ACC001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_account_flagged_case_2():
    result = is_account_flagged(accounts={}, account_id='ACC001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_account_flagged_case_3():
    result = is_account_flagged(accounts={'ACC001': {'flagged': True}}, account_id='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_account_flagged_case_4():
    result = is_account_flagged(accounts={'ACC001': {'flagged': True}}, account_id='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'
