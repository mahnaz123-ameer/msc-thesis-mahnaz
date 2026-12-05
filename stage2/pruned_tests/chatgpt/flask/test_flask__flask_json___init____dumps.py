from flask.json import dumps
import asyncio
import inspect


def test_dumps_case_1():
    result = dumps(obj={'x': {'_foo': 42}})
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'str'


def test_dumps_case_2():
    result = dumps(obj={'a': 1, 'b': 2})
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'str'


def test_dumps_case_3():
    result = dumps(obj='☃')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'str'


def test_dumps_case_4():
    result = dumps(obj={' t': [1, 2, 3]})
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'str'
