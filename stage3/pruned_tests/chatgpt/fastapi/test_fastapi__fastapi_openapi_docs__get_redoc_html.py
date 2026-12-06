from fastapi.openapi.docs import get_redoc_html
import asyncio
import inspect


def test_get_redoc_html_case_1():
    result = get_redoc_html(openapi_url='/docs', title='title')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'HTMLResponse'








