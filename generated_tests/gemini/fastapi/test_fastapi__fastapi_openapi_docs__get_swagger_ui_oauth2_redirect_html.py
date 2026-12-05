import pytest
from fastapi.responses import HTMLResponse
from fastapi.openapi.docs import get_swagger_ui_oauth2_redirect_html


def test_get_swagger_ui_oauth2_redirect_html_return_type():
    """Test that the function returns an instance of HTMLResponse."""
    response = get_swagger_ui_oauth2_redirect_html()
    assert isinstance(response, HTMLResponse)


def test_get_swagger_ui_oauth2_redirect_html_content_not_empty():
    """Test that the HTML content generated is not empty."""
    response = get_swagger_ui_oauth2_redirect_html()
    assert response.body is not None
    assert len(response.body) > 0


def test_get_swagger_ui_oauth2_redirect_html_contains_expected_strings():
    """Test that the returned HTML contains essential Swagger UI redirect scripts and structures."""
    response = get_swagger_ui_oauth2_redirect_html()
    content = response.body.decode("utf-8")

    assert "<!doctype html>" in content
    assert "<title>Swagger UI: OAuth2 Redirect</title>" in content
    assert "swaggerUIRedirectOauth2" in content
    assert "window.close();" in content


def test_get_swagger_ui_oauth2_redirect_html_status_code():
    """Test that the default status code of the returned HTMLResponse is 200."""
    response = get_swagger_ui_oauth2_redirect_html()
    assert response.status_code == 200
