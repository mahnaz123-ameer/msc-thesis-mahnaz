from httpx._content import encode_html
import asyncio
import inspect


def test_encode_html_case_1():
    result = encode_html(html='<p>Hello</p>')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'


def test_encode_html_case_2():
    result = encode_html(html='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'


def test_encode_html_case_3():
    result = encode_html(html='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'
