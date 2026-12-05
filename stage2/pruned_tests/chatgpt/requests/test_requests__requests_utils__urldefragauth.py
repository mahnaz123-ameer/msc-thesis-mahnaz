from requests.utils import urldefragauth
import asyncio
import inspect


def test_urldefragauth_case_1():
    result = urldefragauth(url='http://u:p@example.com/path?a=1#test')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'str'


def test_urldefragauth_case_2():
    result = urldefragauth(url='https://example.com')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'str'


def test_urldefragauth_case_3():
    result = urldefragauth(url='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'str'


def test_urldefragauth_case_4():
    result = urldefragauth(url='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'str'
