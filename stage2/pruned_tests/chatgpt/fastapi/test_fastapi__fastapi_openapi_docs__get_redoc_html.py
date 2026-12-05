from fastapi.openapi.docs import get_redoc_html
import asyncio
import inspect


def test_get_redoc_html_case_1():
    result = get_redoc_html(openapi_url='/docs', title='title')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'HTMLResponse'


def test_get_redoc_html_case_2():
    result = get_redoc_html(openapi_url='hello', title='title')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'HTMLResponse'


def test_get_redoc_html_case_3():
    result = get_redoc_html(openapi_url='https://example.com', title='title')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'HTMLResponse'


def test_get_redoc_html_case_4():
    result = get_redoc_html(openapi_url='', title='title')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'HTMLResponse'


def test_get_redoc_html_case_5():
    result = get_redoc_html(openapi_url='__missing__', title='title')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'HTMLResponse'
