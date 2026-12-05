from flask.ctx import has_request_context
import asyncio
import inspect


def test_has_request_context_case_1():
    result = has_request_context()
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'
