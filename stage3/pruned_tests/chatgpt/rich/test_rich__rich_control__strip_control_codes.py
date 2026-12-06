from rich.control import strip_control_codes
import asyncio
import inspect


def test_strip_control_codes_case_1():
    result = strip_control_codes(text='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'str'








