from fastapi._compat.v2 import create_body_model
import asyncio
import inspect


def test_create_body_model_case_1():
    result = create_body_model(fields=[], model_name='hello')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'ModelMetaclass'






