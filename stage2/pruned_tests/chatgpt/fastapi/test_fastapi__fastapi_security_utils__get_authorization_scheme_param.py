from fastapi.security.utils import get_authorization_scheme_param
import asyncio
import inspect


def test_get_authorization_scheme_param_case_1():
    result = get_authorization_scheme_param(authorization_header_value='hello')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'


def test_get_authorization_scheme_param_case_2():
    result = get_authorization_scheme_param(authorization_header_value=None)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'


def test_get_authorization_scheme_param_case_3():
    result = get_authorization_scheme_param(authorization_header_value='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'


def test_get_authorization_scheme_param_case_4():
    result = get_authorization_scheme_param(authorization_header_value='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'
