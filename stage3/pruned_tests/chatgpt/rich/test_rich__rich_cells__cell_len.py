from rich.cells import cell_len
import asyncio
import inspect


def test_cell_len_case_1():
    result = cell_len(text='1\u200d')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'








