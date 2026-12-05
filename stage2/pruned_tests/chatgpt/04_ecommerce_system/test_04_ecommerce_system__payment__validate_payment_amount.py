from payment import validate_payment_amount
import asyncio
import inspect


def test_validate_payment_amount_case_1():
    result = validate_payment_amount(expected=10, received=10)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_validate_payment_amount_case_2():
    result = validate_payment_amount(expected=0, received=10)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_validate_payment_amount_case_3():
    result = validate_payment_amount(expected=1, received=10)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_validate_payment_amount_case_4():
    result = validate_payment_amount(expected=100, received=10)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_validate_payment_amount_case_5():
    result = validate_payment_amount(expected=-1, received=10)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'
