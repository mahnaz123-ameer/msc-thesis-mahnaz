from flask.helpers import redirect
import asyncio
import inspect


def test_redirect_case_1():
    result = redirect(location='https://localhost')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'Response'








