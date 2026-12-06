from httpx._utils import to_str
import asyncio
import inspect


def test_to_str_case_1():
    result = to_str(value='hello')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'str'






def test_to_str_case_4():
    result = to_str(value='hello', encoding='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'str'


