from flask.helpers import redirect
import asyncio
import inspect


def test_redirect_case_1():
    result = redirect(location='https://localhost')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'Response'


def test_redirect_case_2():
    result = redirect(location='/other')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'Response'


def test_redirect_case_3():
    result = redirect(location='/target')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'Response'


def test_redirect_case_4():
    result = redirect(location='Dhaka')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'Response'


def test_redirect_case_5():
    result = redirect(location='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'Response'
