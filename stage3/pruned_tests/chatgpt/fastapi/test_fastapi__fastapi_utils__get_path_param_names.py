from fastapi.utils import get_path_param_names
import asyncio
import inspect


def test_get_path_param_names_case_1():
    result = get_path_param_names(path='/items/1')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'set'








