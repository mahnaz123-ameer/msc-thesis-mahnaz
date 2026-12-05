from httpx._content import encode_text
import asyncio
import inspect


def test_encode_text_case_1():
    result = encode_text(text='hello world')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'


def test_encode_text_case_2():
    result = encode_text(text='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'


def test_encode_text_case_3():
    result = encode_text(text='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'
