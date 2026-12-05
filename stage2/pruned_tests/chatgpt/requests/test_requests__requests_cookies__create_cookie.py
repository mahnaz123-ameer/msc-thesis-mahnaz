from requests.cookies import create_cookie
import asyncio
import inspect


def test_create_cookie_case_1():
    result = create_cookie(name='Alice', value='hello')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'Cookie'


def test_create_cookie_case_2():
    result = create_cookie(name='', value='hello')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'Cookie'


def test_create_cookie_case_3():
    result = create_cookie(name='__missing__', value='hello')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'Cookie'


def test_create_cookie_case_4():
    result = create_cookie(name='Alice', value='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'Cookie'


def test_create_cookie_case_5():
    result = create_cookie(name='Alice', value='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'Cookie'
