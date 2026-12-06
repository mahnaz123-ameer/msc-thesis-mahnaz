from requests.utils import urldefragauth
import asyncio
import inspect




def test_urldefragauth_case_2():
    result = urldefragauth(url='https://example.com')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'str'




