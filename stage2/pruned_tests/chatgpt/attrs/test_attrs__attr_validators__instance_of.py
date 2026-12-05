from attr.validators import instance_of
import asyncio
import inspect


def test_instance_of_case_1():
    result = instance_of(type='standard')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == '_InstanceOfValidator'


def test_instance_of_case_2():
    result = instance_of(type='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == '_InstanceOfValidator'


def test_instance_of_case_3():
    result = instance_of(type='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == '_InstanceOfValidator'
