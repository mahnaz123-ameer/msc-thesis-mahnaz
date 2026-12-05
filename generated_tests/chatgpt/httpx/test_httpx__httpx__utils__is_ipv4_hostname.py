from httpx._utils import is_ipv4_hostname
import asyncio
import inspect


def test_is_ipv4_hostname_case_1():
    result = is_ipv4_hostname(hostname='example.com')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_ipv4_hostname_case_2():
    result = is_ipv4_hostname(hostname='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_ipv4_hostname_case_3():
    result = is_ipv4_hostname(hostname='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'
