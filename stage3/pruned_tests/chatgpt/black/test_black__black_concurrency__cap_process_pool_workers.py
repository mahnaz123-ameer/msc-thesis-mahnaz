from black.concurrency import cap_process_pool_workers
import asyncio
import inspect


def test_cap_process_pool_workers_case_1():
    result = cap_process_pool_workers(workers=64)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'








