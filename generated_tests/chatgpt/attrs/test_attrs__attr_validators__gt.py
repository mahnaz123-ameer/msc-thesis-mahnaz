from attr.validators import gt
import asyncio
import inspect


def test_gt_case_1():
    result = gt(val='sample')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == '_NumberValidator'


def test_gt_case_2():
    result = gt(val='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == '_NumberValidator'


def test_gt_case_3():
    result = gt(val='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == '_NumberValidator'
