from requests.utils import address_in_network
import asyncio
import inspect


def test_address_in_network_case_1():
    result = address_in_network(ip='192.168.1.1', net='192.168.1.0/24')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'
