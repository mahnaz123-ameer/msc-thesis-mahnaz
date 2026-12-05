from requests.utils import requote_uri
import asyncio
import inspect


def test_requote_uri_case_1():
    result = requote_uri(uri='http://example.com/fiz?buz=%25ppicture')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'str'


def test_requote_uri_case_2():
    result = requote_uri(uri='https://example.com/path?q=1')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'str'


def test_requote_uri_case_3():
    result = requote_uri(uri='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'str'


def test_requote_uri_case_4():
    result = requote_uri(uri='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'str'
