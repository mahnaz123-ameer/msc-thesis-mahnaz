import pytest

from fastapi.responses import HTMLResponse
from fastapi.openapi.docs import get_swagger_ui_oauth2_redirect_html


def _body():
    return get_swagger_ui_oauth2_redirect_html().body.decode("utf-8")


def test_returns_html_response():
    assert isinstance(get_swagger_ui_oauth2_redirect_html(), HTMLResponse)


def test_status_code_200():
    assert get_swagger_ui_oauth2_redirect_html().status_code == 200


def test_media_type_html():
    response = get_swagger_ui_oauth2_redirect_html()
    assert response.media_type == "text/html"
    assert response.headers["content-type"].startswith("text/html")


def test_contains_title():
    assert "<title>Swagger UI: OAuth2 Redirect</title>" in _body()


def test_contains_doctype_and_lang():
    body = _body()
    assert "<!doctype html>" in body
    assert '<html lang="en-US">' in body


def test_contains_redirect_handler():
    body = _body()
    assert "window.opener.swaggerUIRedirectOauth2" in body
    assert "function run ()" in body


def test_contains_authorization_flows():
    body = _body()
    for flow in ("accessCode", "authorizationCode", "authorization_code"):
        assert flow in body


def test_closes_window():
    assert "window.close();" in _body()


def test_has_script_tags():
    body = _body()
    assert body.count("<script>") == 1
    assert body.count("</script>") == 1


def test_output_is_deterministic():
    assert _body() == _body()


def test_returns_new_response_each_call():
    assert get_swagger_ui_oauth2_redirect_html() is not get_swagger_ui_oauth2_redirect_html()


def test_content_length_matches_body():
    response = get_swagger_ui_oauth2_redirect_html()
    assert int(response.headers["content-length"]) == len(response.body)


def test_takes_no_arguments():
    with pytest.raises(TypeError):
        get_swagger_ui_oauth2_redirect_html("extra")
