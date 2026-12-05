from requests.utils import default_headers
import asyncio
import inspect


def test_default_headers_case_1():
    result = default_headers()
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'CaseInsensitiveDict'
