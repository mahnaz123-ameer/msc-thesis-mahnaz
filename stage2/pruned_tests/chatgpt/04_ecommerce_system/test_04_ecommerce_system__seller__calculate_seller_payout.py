from seller import calculate_seller_payout
import asyncio
import inspect


def test_calculate_seller_payout_case_1():
    result = calculate_seller_payout(sale_amount=1000, category='general')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'float'


def test_calculate_seller_payout_case_2():
    result = calculate_seller_payout(sale_amount=0, category='general')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_calculate_seller_payout_case_3():
    result = calculate_seller_payout(sale_amount=1, category='general')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'float'


def test_calculate_seller_payout_case_4():
    result = calculate_seller_payout(sale_amount=10, category='general')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'float'


def test_calculate_seller_payout_case_5():
    result = calculate_seller_payout(sale_amount=100, category='general')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'float'
