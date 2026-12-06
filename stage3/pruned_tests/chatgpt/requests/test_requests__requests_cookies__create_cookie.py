from requests.cookies import create_cookie
import asyncio
import inspect


def test_create_cookie_case_1():
    result = create_cookie(name='Alice', value='hello')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'Cookie'








