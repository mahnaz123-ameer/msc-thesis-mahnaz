from fraud import check_transaction_velocity
import asyncio
import inspect


def test_check_transaction_velocity_case_1():
    result = check_transaction_velocity(transactions={'ACC001': []}, account_id='ACC001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_check_transaction_velocity_case_2():
    result = check_transaction_velocity(transactions={}, account_id='ACC001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_check_transaction_velocity_case_3():
    result = check_transaction_velocity(transactions={'ACC001': []}, account_id='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_check_transaction_velocity_case_4():
    result = check_transaction_velocity(transactions={'ACC001': []}, account_id='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_check_transaction_velocity_case_5():
    result = check_transaction_velocity(transactions={'ACC001': []}, account_id='ACC001', time_window_minutes=30)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'
