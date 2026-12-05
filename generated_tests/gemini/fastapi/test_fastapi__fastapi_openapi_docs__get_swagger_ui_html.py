import pytest
from fastapi.openapi.docs import get_swagger_ui_html


def test_get_swagger_ui_html_basic():
    resp = get_swagger_ui_html(openapi_url="/openapi.json", title="My API")
    body = resp.body.decode("utf-8")
    assert resp.status_code == 200
    assert "text/html" in resp.media_type
    assert "<title>My API</title>" in body
    assert "url: '/openapi.json'" in body
    assert "SwaggerUIBundle(" in body


def test_get_swagger_ui_html_custom_urls_and_oauth():
    resp = get_swagger_ui_html(
        openapi_url="/custom.json",
        title="Custom",
        swagger_js_url="/static/swagger.js",
        swagger_css_url="/static/swagger.css",
        swagger_favicon_url="/static/fav.ico",
        oauth2_redirect_url="/docs/oauth2-redirect",
        init_oauth={"clientId": "abc"},
        swagger_ui_parameters={"docExpansion": "none"},
    )
    body = resp.body.decode("utf-8")
    assert "/static/swagger.js" in body
    assert "/static/swagger.css" in body
    assert "/static/fav.ico" in body
    assert "oauth2RedirectUrl: window.location.origin + '/docs/oauth2-redirect'" in body
    assert "ui.initOAuth(" in body
    assert '"docExpansion": "none"' in body
