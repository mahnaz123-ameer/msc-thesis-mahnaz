from click.termui import unstyle
import asyncio
import inspect


def test_unstyle_case_1():
    result = unstyle(text='\x1b[?25lx y\x1b[?25h')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'str'






