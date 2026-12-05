from attr.validators import in_
import asyncio
import inspect


def test_in_case_1():
    result = in_(options=[1, 2])
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == '_InValidator'


def test_in_case_2():
    result = in_(options=[3, 4, 5])
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == '_InValidator'


def test_in_case_3():
    result = in_(options=[1, 2, 3])
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == '_InValidator'


def test_in_case_4():
    result = in_(options=['--name'])
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == '_InValidator'


def test_in_case_5():
    result = in_(options=[])
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == '_InValidator'
