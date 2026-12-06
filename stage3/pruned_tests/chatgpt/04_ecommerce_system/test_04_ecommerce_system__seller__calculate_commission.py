from seller import calculate_commission
import asyncio
import inspect


def test_calculate_commission_case_1():
    result = calculate_commission(sale_amount=1000, category='general')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'float'








