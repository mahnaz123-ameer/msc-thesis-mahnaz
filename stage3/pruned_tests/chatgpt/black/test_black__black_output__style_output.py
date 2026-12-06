from black.output import style_output
import asyncio
import inspect


def test_style_output_case_1():
    result = style_output(message='hello')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'str'






def test_style_output_case_4():
    result = style_output(message='hello', __sample__=1)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'str'
