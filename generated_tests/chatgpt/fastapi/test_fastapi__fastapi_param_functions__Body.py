from fastapi.param_functions import Body
import asyncio
import inspect


def test_Body_case_1():
    result = Body()
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'Body'


def test_Body_case_2():
    result = Body(default=[])
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'Body'


def test_Body_case_3():
    result = Body(default=1)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'Body'


def test_Body_case_4():
    result = Body(default='teststr')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'Body'


def test_Body_case_5():
    result = Body(embed=None)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'Body'
