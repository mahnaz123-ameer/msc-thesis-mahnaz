from black.handle_ipynb_magics import replace_cell_magics
import asyncio
import inspect


def test_replace_cell_magics_case_1():
    result = replace_cell_magics(src='x = 1\n')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'


def test_replace_cell_magics_case_2():
    result = replace_cell_magics(src='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'


def test_replace_cell_magics_case_3():
    result = replace_cell_magics(src='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'
