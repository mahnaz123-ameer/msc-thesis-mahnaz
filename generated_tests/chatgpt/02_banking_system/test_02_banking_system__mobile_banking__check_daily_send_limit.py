from mobile_banking import check_daily_send_limit
import asyncio
import inspect


def test_check_daily_send_limit_case_1():
    result = check_daily_send_limit(wallets={'WAL001': {'sent_today': 10}}, wallet_id='WAL001', new_amount=1000)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_check_daily_send_limit_case_2():
    result = check_daily_send_limit(wallets={}, wallet_id='WAL001', new_amount=1000)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_check_daily_send_limit_case_3():
    result = check_daily_send_limit(wallets={'WAL001': {'sent_today': 10}}, wallet_id='', new_amount=1000)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_check_daily_send_limit_case_4():
    result = check_daily_send_limit(wallets={'WAL001': {'sent_today': 10}}, wallet_id='__missing__', new_amount=1000)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_check_daily_send_limit_case_5():
    result = check_daily_send_limit(wallets={'WAL001': {'sent_today': 10}}, wallet_id='WAL001', new_amount=0)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'
