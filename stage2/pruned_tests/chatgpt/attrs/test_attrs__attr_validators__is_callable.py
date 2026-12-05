from attr.validators import is_callable
import asyncio
import inspect


def test_is_callable_case_1():
    result = is_callable()
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == '_IsCallableValidator'
