from fastapi.param_functions import Path
import asyncio
import inspect


def test_Path_case_1():
    result = Path()
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'Path'


def test_Path_case_2():
    result = Path(alias='p_alias')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'Path'


def test_Path_case_3():
    result = Path(alias=None)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'Path'




