from httpx._content import encode_json
import asyncio
import inspect


def test_encode_json_case_1():
    result = encode_json(json=None)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'
