from black.trans import TErr
import asyncio
import inspect


def test_TErr_case_1():
    result = TErr(err_msg='hello')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'Err'




