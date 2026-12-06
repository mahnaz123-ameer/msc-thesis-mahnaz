from rich.color import parse_rgb_hex
import asyncio
import inspect


def test_parse_rgb_hex_case_1():
    result = parse_rgb_hex(hex_color='aabbcc')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'ColorTriplet'
