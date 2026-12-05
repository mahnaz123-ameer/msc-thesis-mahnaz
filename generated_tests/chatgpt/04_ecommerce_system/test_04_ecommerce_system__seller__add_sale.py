from seller import add_sale
import asyncio
import inspect


def test_add_sale_case_1():
    result = add_sale(sellers={'SEL001': {'total_sales': 12, 'total_revenue': 1010, 'pending_payout': 910.0}}, seller_id='SEL001', sale_amount=1000, category='general')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'


def test_add_sale_case_2():
    result = add_sale(sellers={}, seller_id='SEL001', sale_amount=1000, category='general')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'


def test_add_sale_case_3():
    result = add_sale(sellers={'SEL001': {'total_sales': 12, 'total_revenue': 1010, 'pending_payout': 910.0}}, seller_id='', sale_amount=1000, category='general')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'


def test_add_sale_case_4():
    result = add_sale(sellers={'SEL001': {'total_sales': 12, 'total_revenue': 1010, 'pending_payout': 910.0}}, seller_id='__missing__', sale_amount=1000, category='general')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'


def test_add_sale_case_5():
    result = add_sale(sellers={'SEL001': {'total_sales': 12, 'total_revenue': 1010, 'pending_payout': 910.0}}, seller_id='SEL001', sale_amount=0, category='general')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'
