from black.files import find_user_pyproject_toml
import asyncio
import inspect


def test_find_user_pyproject_toml_case_1():
    result = find_user_pyproject_toml()
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'PosixPath'
