from seller import calculate_seller_payout
import asyncio
import inspect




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




