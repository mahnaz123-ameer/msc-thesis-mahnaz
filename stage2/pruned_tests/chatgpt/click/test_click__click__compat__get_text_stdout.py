import pytest
from click._compat import get_text_stdout
import asyncio
import inspect


def test_get_text_stdout_case_1():
    result = get_text_stdout()
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert callable(result.write)


def test_get_text_stdout_case_2():
    result = get_text_stdout(encoding=None)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert callable(result.write)


def test_get_text_stdout_rejects_empty_encoding():
    with pytest.raises(LookupError):
        get_text_stdout(encoding='')


def test_get_text_stdout_rejects_unknown_encoding():
    with pytest.raises(LookupError):
        get_text_stdout(encoding='__missing__')


def test_get_text_stdout_case_5():
    result = get_text_stdout(errors=None)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert callable(result.write)
