from rich.control import escape_control_codes
import asyncio
import inspect


def test_escape_control_codes_case_1():
    result = escape_control_codes(text='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'str'








