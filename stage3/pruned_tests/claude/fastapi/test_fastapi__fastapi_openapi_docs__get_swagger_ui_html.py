import pytest
from fastapi.responses import HTMLResponse
from fastapi.openapi.docs import get_swagger_ui_html


def _html(**kwargs):
    kwargs.setdefault("openapi_url", "/openapi.json")
    kwargs.setdefault("title", "My API - Swagger UI")
    return get_swagger_ui_html(**kwargs).body.decode()


def test_returns_html_response():
    resp = get_swagger_ui_html(openapi_url="/openapi.json", title="T")
    assert isinstance(resp, HTMLResponse)
    assert resp.status_code == 200
    assert resp.media_type == "text/html"


def test_contains_title():
    assert "<title>My API - Swagger UI</title>" in _html()


def test_contains_openapi_url():
    assert "url: '/custom/openapi.json'" in _html(openapi_url="/custom/openapi.json")


def test_default_cdn_urls():
    html = _html()
    assert "https://cdn.jsdelivr.net/npm/swagger-ui-dist@5/swagger-ui-bundle.js" in html
    assert "https://cdn.jsdelivr.net/npm/swagger-ui-dist@5/swagger-ui.css" in html
    assert "https://fastapi.tiangolo.com/img/favicon.png" in html


def test_custom_static_urls():
    html = _html(
        swagger_js_url="/static/swagger.js",
        swagger_css_url="/static/swagger.css",
        swagger_favicon_url="/static/fav.ico",
    )
    assert '<script src="/static/swagger.js"></script>' in html
    assert 'href="/static/swagger.css"' in html
    assert 'href="/static/fav.ico"' in html
    assert "cdn.jsdelivr.net" not in html


def test_default_parameters_present():
    html = _html()
    assert '"dom_id": "#swagger-ui"' in html
    assert '"deepLinking": true' in html


def test_custom_swagger_ui_parameters_override():
    html = _html(swagger_ui_parameters={"deepLinking": False})
    assert '"deepLinking": false' in html
    assert '"deepLinking": true' not in html


def test_custom_swagger_ui_parameters_added():
    html = _html(swagger_ui_parameters={"syntaxHighlight": {"theme": "obsidian"}})
    assert '"syntaxHighlight"' in html
    assert "obsidian" in html


def test_defaults_not_mutated():
    from fastapi.openapi.docs import swagger_ui_default_parameters

    before = dict(swagger_ui_default_parameters)
    _html(swagger_ui_parameters={"newParam": 1})
    assert swagger_ui_default_parameters == before


def test_oauth2_redirect_url():
    html = _html(oauth2_redirect_url="/docs/oauth2-redirect")
    assert "oauth2RedirectUrl: window.location.origin + '/docs/oauth2-redirect'" in html


def test_no_oauth2_redirect_by_default():
    assert "oauth2RedirectUrl" not in _html()


def test_empty_oauth2_redirect_url_ignored():
    assert "oauth2RedirectUrl" not in _html(oauth2_redirect_url="")


def test_init_oauth():
    html = _html(init_oauth={"clientId": "my-client", "appName": "app"})
    assert "ui.initOAuth(" in html
    assert '"clientId": "my-client"' in html


def test_no_init_oauth_by_default():
    assert "initOAuth" not in _html()


def test_empty_init_oauth_ignored():
    assert "initOAuth" not in _html(init_oauth={})


def test_init_oauth_script_injection_escaped():
    html = _html(init_oauth={"clientId": "</script><script>alert(1)</script>"})
    assert "</script><script>alert(1)" not in html


def test_html_structure():
    html = _html()
    assert "<!DOCTYPE html>" in html
    assert '<div id="swagger-ui">' in html
    assert "SwaggerUIBundle" in html
    assert html.strip().endswith("</html>")


def test_positional_arguments_rejected():
    with pytest.raises(TypeError):
        get_swagger_ui_html("/openapi.json", "title")


def test_missing_required_arguments():
    with pytest.raises(TypeError):
        get_swagger_ui_html(title="x")
    with pytest.raises(TypeError):
        get_swagger_ui_html(openapi_url="/o.json")
