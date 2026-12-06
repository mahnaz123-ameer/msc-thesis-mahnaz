import pytest
from fastapi.openapi.docs import get_redoc_html
from fastapi.responses import HTMLResponse


def test_get_redoc_html_defaults():
    response = get_redoc_html(
        openapi_url="/openapi.json",
        title="Test API - ReDoc",
    )
    
    assert isinstance(response, HTMLResponse)
    assert response.status_code == 200
    
    content = response.body.decode()
    assert "<title>Test API - ReDoc</title>" in content
    assert 'spec-url="/openapi.json"' in content
    assert 'https://cdn.jsdelivr.net/npm/redoc@2/bundles/redoc.standalone.js' in content
    assert 'https://fastapi.tiangolo.com/img/favicon.png' in content
    assert 'https://fonts.googleapis.com/css?family=Montserrat' in content


def test_get_redoc_html_custom_urls():
    response = get_redoc_html(
        openapi_url="http://localhost:8000/api/v1/openapi.json",
        title="Custom Title",
        redoc_js_url="https://example.com/redoc.js",
        redoc_favicon_url="https://example.com/favicon.ico",
        with_google_fonts=False,
    )
    
    assert isinstance(response, HTMLResponse)
    content = response.body.decode()
    
    assert "<title>Custom Title</title>" in content
    assert 'spec-url="http://localhost:8000/api/v1/openapi.json"' in content
    assert 'src="https://example.com/redoc.js"' in content
    assert 'href="https://example.com/favicon.ico"' in content
    assert 'https://fonts.googleapis.com' not in content


def test_get_redoc_html_empty_inputs():
    response = get_redoc_html(
        openapi_url="",
        title="",
        redoc_js_url="",
        redoc_favicon_url="",
        with_google_fonts=True,
    )
    
    assert isinstance(response, HTMLResponse)
    content = response.body.decode()
    
    assert "<title></title>" in content
    assert 'spec-url=""' in content
    assert 'src=""' in content
    assert 'href=""' in content
    assert 'https://fonts.googleapis.com' in content
