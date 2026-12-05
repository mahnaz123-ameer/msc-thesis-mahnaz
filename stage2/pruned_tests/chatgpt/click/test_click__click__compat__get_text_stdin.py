from click._compat import get_text_stdin
import asyncio
import inspect


def test_get_text_stdin_case_1():
    result = get_text_stdin()
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert callable(result.read)


def test_get_text_stdin_case_2():
    result = get_text_stdin(encoding=None)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert callable(result.read)


def test_get_text_stdin_case_3():
    result = get_text_stdin(errors=None)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert callable(result.read)


def test_get_text_stdin_case_4():
    result = get_text_stdin(errors='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert callable(result.read)


def test_get_text_stdin_case_5():
    result = get_text_stdin(errors='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert callable(result.read)
