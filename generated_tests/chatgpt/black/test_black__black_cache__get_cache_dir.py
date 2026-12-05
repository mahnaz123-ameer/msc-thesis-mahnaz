from black.cache import get_cache_dir
import asyncio
import inspect


def test_get_cache_dir_case_1():
    result = get_cache_dir()
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'PosixPath'
