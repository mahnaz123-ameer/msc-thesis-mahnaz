from fastapi.param_functions import Depends
import asyncio
import inspect


def test_Depends_case_1():
    result = Depends()
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'Depends'


def test_Depends_case_2():
    result = Depends(use_cache=False)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'Depends'


def test_Depends_case_3():
    result = Depends(scope='request')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'Depends'


def test_Depends_case_4():
    result = Depends(scope=None)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'Depends'


def test_Depends_case_5():
    result = Depends(scope='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'Depends'
