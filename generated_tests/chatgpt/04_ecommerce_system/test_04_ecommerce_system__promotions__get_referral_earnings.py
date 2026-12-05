from promotions import get_referral_earnings
import asyncio
import inspect


def test_get_referral_earnings_case_1():
    result = get_referral_earnings(referrals={'USE001': {'bonus': 'sample'}}, user_id='USE001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'str'


def test_get_referral_earnings_case_2():
    result = get_referral_earnings(referrals={}, user_id='USE001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_get_referral_earnings_case_3():
    result = get_referral_earnings(referrals={'USE001': {'bonus': 'sample'}}, user_id='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_get_referral_earnings_case_4():
    result = get_referral_earnings(referrals={'USE001': {'bonus': 'sample'}}, user_id='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'
