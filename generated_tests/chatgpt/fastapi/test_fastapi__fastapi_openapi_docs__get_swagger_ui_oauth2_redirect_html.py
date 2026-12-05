from fastapi.openapi.docs import get_swagger_ui_oauth2_redirect_html
import asyncio
import inspect


def test_get_swagger_ui_oauth2_redirect_html_case_1():
    result = get_swagger_ui_oauth2_redirect_html()
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'HTMLResponse'
