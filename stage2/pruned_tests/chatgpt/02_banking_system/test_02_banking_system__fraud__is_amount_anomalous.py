from fraud import is_amount_anomalous
import asyncio
import inspect


def test_is_amount_anomalous_case_1():
    result = is_amount_anomalous(amount=1000, account_average=10)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_amount_anomalous_case_2():
    result = is_amount_anomalous(amount=0, account_average=10)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_amount_anomalous_case_3():
    result = is_amount_anomalous(amount=1, account_average=10)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_amount_anomalous_case_4():
    result = is_amount_anomalous(amount=10, account_average=10)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_amount_anomalous_case_5():
    result = is_amount_anomalous(amount=100, account_average=10)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'
