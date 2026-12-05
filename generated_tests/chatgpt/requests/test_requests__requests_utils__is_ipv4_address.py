from requests.utils import is_ipv4_address
import asyncio
import inspect


def test_is_ipv4_address_case_1():
    result = is_ipv4_address(string_ip='8.8.8.8')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_ipv4_address_case_2():
    result = is_ipv4_address(string_ip='hello')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_ipv4_address_case_3():
    result = is_ipv4_address(string_ip='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_ipv4_address_case_4():
    result = is_ipv4_address(string_ip='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'
