from promotions import deactivate_voucher
import asyncio
import inspect


def test_deactivate_voucher_case_1():
    result = deactivate_voucher(vouchers={'x = 1': {'active': False}}, code='x = 1')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'


def test_deactivate_voucher_case_2():
    result = deactivate_voucher(vouchers={}, code='x = 1')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'


def test_deactivate_voucher_case_3():
    result = deactivate_voucher(vouchers={'x = 1': {'active': False}}, code='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'


def test_deactivate_voucher_case_4():
    result = deactivate_voucher(vouchers={'x = 1': {'active': False}}, code='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'
