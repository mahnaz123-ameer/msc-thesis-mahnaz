from promotions import generate_referral_code
import asyncio
import inspect


def test_generate_referral_code_case_1():
    result = generate_referral_code(user_id='USE001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'str'


def test_generate_referral_code_case_2():
    result = generate_referral_code(user_id='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'str'


def test_generate_referral_code_case_3():
    result = generate_referral_code(user_id='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'str'
