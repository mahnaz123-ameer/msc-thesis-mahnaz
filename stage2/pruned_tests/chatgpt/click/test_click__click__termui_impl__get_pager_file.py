from click._termui_impl import get_pager_file
import asyncio
import inspect


def test_get_pager_file_case_1():
    result = get_pager_file()
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == '_GeneratorContextManager'


def test_get_pager_file_case_2():
    result = get_pager_file(color=True)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == '_GeneratorContextManager'


def test_get_pager_file_case_3():
    result = get_pager_file(color=None)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == '_GeneratorContextManager'
