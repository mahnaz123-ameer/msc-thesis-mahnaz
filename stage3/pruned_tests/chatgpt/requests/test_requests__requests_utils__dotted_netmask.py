from requests.utils import dotted_netmask
import asyncio
import inspect


def test_dotted_netmask_case_1():
    result = dotted_netmask(mask=8)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'str'




def test_dotted_netmask_case_3():
    result = dotted_netmask(mask=0)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'str'


