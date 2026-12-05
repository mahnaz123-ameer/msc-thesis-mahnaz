import pytest

from fastapi.responses import HTMLResponse
from fastapi.openapi.docs import get_redoc_html


def _html(**kwargs):
    kwargs.setdefault("openapi_url", "/openapi.json")
    kwargs.setdefault("title", "My API - ReDoc")
    return get_redoc_html(**kwargs).body.decode("utf-8")


def test_returns_html_response():
    response = get_redoc_html(openapi_url="/openapi.json", title="Docs")
    assert isinstance(response, HTMLResponse)
    assert response.status_code == 200
    assert response.media_type == "text/html"


def test_title_included():
    assert "<title>My API - ReDoc</title>" in _html()


def test_openapi_url_in_redoc_tag():
    assert '<redoc spec-url="/api/v1/openapi.json"></redoc>' in _html(openapi_url="/api/v1/openapi.json")


def test_default_js_url():
    html = _html()
    assert '<script src="https://cdn.jsdelivr.net/npm/redoc@2/bundles/redoc.standalone.js">' in html


def test_custom_js_url():
    html = _html(redoc_js_url="/static/redoc.js")
    assert '<script src="/static/redoc.js">' in html
    assert "cdn.jsdelivr.net" not in html


def test_default_favicon():
    assert 'href="https://fastapi.tiangolo.com/img/favicon.png"' in _html()


def test_custom_favicon():
    assert '<link rel="shortcut icon" href="/static/icon.png">' in _html(redoc_favicon_url="/static/icon.png")


def test_google_fonts_included_by_default():
    assert "fonts.googleapis.com" in _html()


def test_google_fonts_can_be_disabled():
    assert "fonts.googleapis.com" not in _html(with_google_fonts=False)


def test_html_structure():
    html = _html()
    assert "<!DOCTYPE html>" in html
    assert '<meta charset="utf-8"/>' in html
    assert "<noscript>" in html
    assert "</html>" in html


def test_css_braces_rendered_single():
    html = _html()
    assert "body {" in html
    assert "{{" not in html


def test_empty_title():
    assert "<title></title>" in _html(title="")


def test_title_with_unicode():
    response = get_redoc_html(openapi_url="/o.json", title="Dökümantasyon ✓")
    assert "Dökümantasyon ✓" in response.body.decode("utf-8")


def test_title_not_escaped():
    assert "<title>A & B</title>" in _html(title="A & B")


def test_content_length_header_matches_body():
    response = get_redoc_html(openapi_url="/openapi.json", title="Docs")
    assert int(response.headers["content-length"]) == len(response.body)


def test_arguments_are_keyword_only():
    with pytest.raises(TypeError):
        get_redoc_html("/openapi.json", "Docs")


def test_missing_openapi_url_raises():
    with pytest.raises(TypeError):
        get_redoc_html(title="Docs")


def test_missing_title_raises():
    with pytest.raises(TypeError):
        get_redoc_html(openapi_url="/openapi.json")
