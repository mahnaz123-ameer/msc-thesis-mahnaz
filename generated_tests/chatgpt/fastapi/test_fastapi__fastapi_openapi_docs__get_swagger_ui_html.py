from fastapi.openapi.docs import get_swagger_ui_html
import json
import pytest


def test_get_swagger_ui_html_01_normal_example():
    result = get_swagger_ui_html(openapi_url='/docs', title='title')
    assert type(result).__name__ == 'HTMLResponse'

def test_get_swagger_ui_html_02_from_the_library_s_tests_openapi_url():
    result = get_swagger_ui_html(openapi_url='/openapi.json', title='title')
    assert type(result).__name__ == 'HTMLResponse'

def test_get_swagger_ui_html_03_example_openapi_url():
    result = get_swagger_ui_html(openapi_url='hello', title='title')
    assert type(result).__name__ == 'HTMLResponse'

def test_get_swagger_ui_html_04_openapi_url():
    result = get_swagger_ui_html(openapi_url='https://example.com', title='title')
    assert type(result).__name__ == 'HTMLResponse'

def test_get_swagger_ui_html_05_empty_string_openapi_url():
    result = get_swagger_ui_html(openapi_url='', title='title')
    assert type(result).__name__ == 'HTMLResponse'

def test_get_swagger_ui_html_06_missing_value_openapi_url():
    result = get_swagger_ui_html(openapi_url='__missing__', title='title')
    assert type(result).__name__ == 'HTMLResponse'

def test_get_swagger_ui_html_07_none_input_openapi_url():
    result = get_swagger_ui_html(openapi_url=None, title='title')
    assert type(result).__name__ == 'HTMLResponse'

def test_get_swagger_ui_html_08_alternate_value_openapi_url():
    result = get_swagger_ui_html(openapi_url='/docs_edge', title='title')
    assert type(result).__name__ == 'HTMLResponse'

def test_get_swagger_ui_html_09_from_the_library_s_tests_title():
    result = get_swagger_ui_html(openapi_url='/docs', title='Test')
    assert type(result).__name__ == 'HTMLResponse'

def test_get_swagger_ui_html_10_example_title():
    result = get_swagger_ui_html(openapi_url='/docs', title='Sample title')
    assert type(result).__name__ == 'HTMLResponse'
