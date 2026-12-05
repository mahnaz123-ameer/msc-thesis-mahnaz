from fastapi._compat.v2 import create_body_model
import asyncio
import inspect


def test_create_body_model_case_1():
    result = create_body_model(fields=[], model_name='hello')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'ModelMetaclass'


def test_create_body_model_case_2():
    result = create_body_model(fields=[], model_name='Alice')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'ModelMetaclass'


def test_create_body_model_case_3():
    result = create_body_model(fields=[], model_name='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'ModelMetaclass'


def test_create_body_model_case_4():
    result = create_body_model(fields=[], model_name='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'ModelMetaclass'
