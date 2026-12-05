from click._compat import get_text_stderr
import asyncio
import inspect


def test_get_text_stderr_case_1():
    result = get_text_stderr()
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert callable(result.write)


def test_get_text_stderr_case_2():
    result = get_text_stderr(encoding=None)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert callable(result.write)


def test_get_text_stderr_case_3():
    result = get_text_stderr(errors=None)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert callable(result.write)


def test_get_text_stderr_case_4():
    result = get_text_stderr(errors='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert callable(result.write)


def test_get_text_stderr_case_5():
    result = get_text_stderr(errors='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert callable(result.write)
