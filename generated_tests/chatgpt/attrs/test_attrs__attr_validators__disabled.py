from attr.validators import disabled
import asyncio
import inspect


def test_disabled_case_1():
    result = disabled()
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == '_GeneratorContextManager'
