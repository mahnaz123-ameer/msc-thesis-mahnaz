from fastapi.param_functions import Security
import asyncio
import inspect


def test_Security_case_1():
    result = Security()
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'Security'


def test_Security_case_2():
    result = Security(scopes=None)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'Security'


def test_Security_case_3():
    result = Security(scopes=[])
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'Security'


def test_Security_case_4():
    result = Security(scopes=[1, 2, 3])
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'Security'


def test_Security_case_5():
    result = Security(scopes=['a', 'b'])
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'Security'
