from click._compat import strip_ansi
import asyncio
import inspect


def test_strip_ansi_case_1():
    result = strip_ansi(value='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'str'








