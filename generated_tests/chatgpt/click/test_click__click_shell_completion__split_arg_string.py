from click.shell_completion import split_arg_string
import asyncio
import inspect


def test_split_arg_string_case_1():
    result = split_arg_string(string='cli a b c')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'list'


def test_split_arg_string_case_2():
    result = split_arg_string(string='hello world')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'list'


def test_split_arg_string_case_3():
    result = split_arg_string(string='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'list'


def test_split_arg_string_case_4():
    result = split_arg_string(string='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'list'
