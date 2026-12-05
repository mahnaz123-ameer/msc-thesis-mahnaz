import pytest
from aiohttp import web
from blackd import make_app, DEFAULT_MAX_BODY_SIZE


def test_make_app_default():
    """Test creating the app with default parameters."""
    app = make_app()
    assert isinstance(app, web.Application)
    assert app._client_max_size == DEFAULT_MAX_BODY_SIZE
    
    # Verify routes are correctly set up
    routes = list(app.router.routes())
    assert len(routes) == 1
    assert routes[0].method == "POST"
    assert routes[0].path == "/"


def test_make_app_custom_max_body_size():
    """Test creating the app with a custom max body size."""
    custom_size = 1024 * 1024  # 1 MB
    app = make_app(max_body_size=custom_size)
    assert isinstance(app, web.Application)
    assert app._client_max_size == custom_size


def test_make_app_cors_origins():
    """Test creating the app with specific CORS allow origins."""
    origins = ("https://example.com", "https://sub.example.com")
    app = make_app(cors_allow_origins=origins)
    assert isinstance(app, web.Application)
    
    # Since aiohttp-cors stores origins internally, we can verify the app builds correctly
    # with multiple origins provided.
    assert len(app.middlewares) == 1


def test_make_app_invalid_max_body_size_type():
    """Test that passing invalid types for max_body_size raises appropriate errors (if any)."""
    with pytest.raises((TypeError, ValueError)):
        make_app(max_body_size="not-an-int")


def test_make_app_invalid_cors_origins_type():
    """Test that passing invalid types for cors_allow_origins raises appropriate errors."""
    with pytest.raises(TypeError):
        # cors_allow_origins expects a tuple of strings, not a single string
        make_app(cors_allow_origins="https://example.com")  # type: ignore
