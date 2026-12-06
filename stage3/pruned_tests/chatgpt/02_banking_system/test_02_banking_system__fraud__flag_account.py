from fraud import flag_account
import asyncio
import inspect


def test_flag_account_case_1():
    result = flag_account(accounts={'ACC001': {'flagged': True, 'flag_reason': ''}}, account_id='ACC001', reason='Requested by user')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'


def test_flag_account_case_2():
    result = flag_account(accounts={}, account_id='ACC001', reason='Requested by user')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'


def test_flag_account_case_3():
    result = flag_account(accounts={'ACC001': {'flagged': True, 'flag_reason': ''}}, account_id='', reason='Requested by user')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'




