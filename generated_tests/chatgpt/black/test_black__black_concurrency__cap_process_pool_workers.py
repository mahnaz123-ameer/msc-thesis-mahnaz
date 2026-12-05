from black.concurrency import cap_process_pool_workers
import asyncio
import inspect


def test_cap_process_pool_workers_case_1():
    result = cap_process_pool_workers(workers=64)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_cap_process_pool_workers_case_2():
    result = cap_process_pool_workers(workers=1)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_cap_process_pool_workers_case_3():
    result = cap_process_pool_workers(workers=0)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_cap_process_pool_workers_case_4():
    result = cap_process_pool_workers(workers=10)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_cap_process_pool_workers_case_5():
    result = cap_process_pool_workers(workers=100)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'
