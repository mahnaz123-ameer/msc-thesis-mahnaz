from medicine import is_expired
import asyncio
import inspect


def test_is_expired_case_1():
    result = is_expired(inventory={'MED001': {'expiry_date': 10}}, med_id='MED001', today=10)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_expired_case_2():
    result = is_expired(inventory={}, med_id='MED001', today=10)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_expired_case_3():
    result = is_expired(inventory={'MED001': {'expiry_date': 10}}, med_id='', today=10)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_expired_case_4():
    result = is_expired(inventory={'MED001': {'expiry_date': 10}}, med_id='__missing__', today=10)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_expired_case_5():
    result = is_expired(inventory={'MED001': {'expiry_date': 10}}, med_id='MED001', today=0)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'
