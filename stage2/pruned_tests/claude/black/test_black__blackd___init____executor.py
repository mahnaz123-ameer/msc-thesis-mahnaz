from concurrent.futures import Executor, ProcessPoolExecutor

import pytest

pytest.importorskip("aiohttp")

from blackd import executor


def test_returns_executor():
    ex = executor()
    assert isinstance(ex, Executor)


def test_returns_process_pool_executor():
    assert isinstance(executor(), ProcessPoolExecutor)


def test_is_cached_same_instance():
    assert executor() is executor()


def test_max_workers_positive():
    ex = executor()
    assert ex._max_workers >= 1


def test_cache_clear_creates_new_instance():
    first = executor()
    executor.cache_clear()
    try:
        second = executor()
        assert second is not first
        assert isinstance(second, ProcessPoolExecutor)
    finally:
        first.shutdown(wait=False)


def test_takes_no_arguments():
    with pytest.raises(TypeError):
        executor(4)
