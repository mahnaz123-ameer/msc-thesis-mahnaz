from mobile_banking import calculate_payment_convenience_fee
import asyncio
import inspect




def test_calculate_payment_convenience_fee_case_2():
    result = calculate_payment_convenience_fee(amount=0)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'NoneType'


def test_calculate_payment_convenience_fee_case_3():
    result = calculate_payment_convenience_fee(amount=1)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'float'




