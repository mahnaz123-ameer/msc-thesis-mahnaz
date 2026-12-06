from fastapi._compat.shared import is_pydantic_v1_model_instance
import asyncio
import inspect


def test_is_pydantic_v1_model_instance_case_1():
    result = is_pydantic_v1_model_instance(obj=None)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'
