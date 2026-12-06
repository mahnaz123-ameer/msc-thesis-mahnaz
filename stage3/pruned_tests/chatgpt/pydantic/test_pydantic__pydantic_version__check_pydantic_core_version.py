from pydantic.version import check_pydantic_core_version
import asyncio
import inspect


def test_check_pydantic_core_version_case_1():
    result = check_pydantic_core_version()
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'
