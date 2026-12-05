from pydantic.version import version_short
import asyncio
import inspect


def test_version_short_case_1():
    result = version_short()
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'str'
