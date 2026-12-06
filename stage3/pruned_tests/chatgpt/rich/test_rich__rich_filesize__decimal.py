from rich.filesize import decimal
import asyncio
import inspect


def test_decimal_case_1():
    result = decimal(size=0)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'str'








