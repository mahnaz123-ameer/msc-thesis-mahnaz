from fastapi.utils import generate_operation_id_for_path
import asyncio
import inspect


def test_generate_operation_id_for_path_case_1():
    result = generate_operation_id_for_path(name='Alice', path='/items/1', method='card')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'str'








