import pytest
import http.cookiejar as cookielib
from requests.cookies import create_cookie


def test_create_cookie_basic():
    """Test creating a cookie with only required name and value arguments."""
    cookie = create_cookie("session_id", "12345")
    
    assert isinstance(cookie, cookielib.Cookie)
    assert cookie.name == "session_id"
    assert cookie.value == "12345"
    assert cookie.domain == ""
    assert cookie.path == "/"
    assert cookie.secure is False
    assert cookie.domain_specified is False
    assert cookie.path_specified is True
    assert cookie.port_specified is False
    assert cookie.domain_initial_dot is False


def test_create_cookie_with_custom_kwargs():
    """Test creating a cookie with valid optional keyword arguments."""
    cookie = create_cookie(
        name="user",
        value="alice",
        domain="example.com",
        path="/api",
        secure=True,
        expires=1600000000,
        port="8080"
    )

    assert cookie.name == "user"
    assert cookie.value == "alice"
    assert cookie.domain == "example.com"
    assert cookie.path == "/api"
    assert cookie.secure is True
    assert cookie.expires == 1600000000
    assert cookie.port == "8080"
    
    # Check derived flags
    assert cookie.domain_specified is True
    assert cookie.path_specified is True
    assert cookie.port_specified is True
    assert cookie.domain_initial_dot is False


def test_create_cookie_domain_initial_dot():
    """Test that domain_initial_dot is correctly set when domain starts with a dot."""
    cookie = create_cookie("foo", "bar", domain=".example.com")
    
    assert cookie.domain == ".example.com"
    assert cookie.domain_specified is True
    assert cookie.domain_initial_dot is True


def test_create_cookie_invalid_argument():
    """Test that passing unexpected keyword arguments raises a TypeError."""
    with pytest.raises(TypeError) as exc_info:
        create_cookie("name", "value", invalid_arg="unexpected", another_bad=123)
    
    error_message = str(exc_info.value)
    assert "create_cookie() got unexpected keyword arguments" in error_message
    assert "invalid_arg" in error_message or "another_bad" in error_message
