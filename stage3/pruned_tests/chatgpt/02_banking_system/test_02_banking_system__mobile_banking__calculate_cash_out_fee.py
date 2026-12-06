from mobile_banking import calculate_cash_out_fee
import asyncio
import inspect




def test_calculate_cash_out_fee_case_2():
    result = calculate_cash_out_fee(amount=0)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'NoneType'


def test_calculate_cash_out_fee_case_3():
    result = calculate_cash_out_fee(amount=1)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'float'




