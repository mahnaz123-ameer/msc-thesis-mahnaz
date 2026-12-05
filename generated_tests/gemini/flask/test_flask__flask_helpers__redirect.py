import pytest
from flask import Flask
from flask.helpers import redirect
from werkzeug.wrappers import Response as BaseResponse


def test_redirect_without_app_default_code():
    """Test redirection without an active application context.
    
    Verifies default status code is 303 as per versionchanged 3.2.
    """
    location = "https://example.com/target"
    response = redirect(location)
    
    assert response.status_code == 303
    assert response.headers["Location"] == location


def test_redirect_without_app_custom_code():
    """Test redirection without an active app context using a custom status code."""
    location = "/home"
    code = 301
    response = redirect(location, code=code)
    
    assert response.status_code == code
    assert response.headers["Location"] == location


def test_redirect_without_app_custom_response_class():
    """Test redirection without an active app context using a custom Response class."""
    location = "/custom"
    
    class CustomResponse(BaseResponse):
        pass

    response = redirect(location, code=302, Response=CustomResponse)
    
    assert isinstance(response, CustomResponse)
    assert response.status_code == 302
    assert response.headers["Location"] == location


def test_redirect_with_active_app():
    """Test redirection when an active Flask application context is present.
    
    Should use app.redirect method instead of werkzeug's directly.
    """
    app = Flask(__name__)
    
    location = "/app-redirect"
    code = 307

    with app.app_context():
        response = redirect(location, code=code)
        
        assert response.status_code == code
        assert response.headers["Location"] == location


def test_redirect_invalid_location_type():
    """Test passing invalid type (e.g., None or non-string) for location.
    
    Werkzeug's redirect expects a string/bytes-like location; passing None 
    should raise a TypeError.
    """
    with pytest.raises(TypeError):
        redirect(None)  # type: ignore[arg-type]
