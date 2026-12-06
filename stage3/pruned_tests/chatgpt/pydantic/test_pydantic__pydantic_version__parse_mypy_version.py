from pydantic.version import parse_mypy_version
import asyncio
import inspect


def test_parse_mypy_version_case_1():
    result = parse_mypy_version(version='1.11.0')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'


