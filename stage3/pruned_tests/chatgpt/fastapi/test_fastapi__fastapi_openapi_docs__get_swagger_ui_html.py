from fastapi.openapi.docs import get_swagger_ui_html
import json
import pytest


def test_get_swagger_ui_html_01_normal_example():
    result = get_swagger_ui_html(openapi_url='/docs', title='title')
    assert type(result).__name__ == 'HTMLResponse'






def test_get_swagger_ui_html_07_none_input_openapi_url():
    result = get_swagger_ui_html(openapi_url=None, title='title')
    assert type(result).__name__ == 'HTMLResponse'



