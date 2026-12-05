from flask.ctx import has_app_context
import asyncio
import inspect


def test_has_app_context_case_1():
    result = has_app_context()
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'
