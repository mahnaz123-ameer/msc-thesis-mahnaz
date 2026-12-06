import pytest

web = pytest.importorskip("aiohttp.web")

from blackd import make_app


def _post_root_routes(app):
    return [
        r for r in app.router.routes()
        if r.method == "POST" and r.resource is not None and r.resource.canonical == "/"
    ]


def test_returns_application():
    app = make_app()
    assert isinstance(app, web.Application)


def test_has_post_root_route():
    app = make_app()
    assert len(_post_root_routes(app)) == 1


def test_no_get_route_on_root():
    app = make_app()
    methods = {r.method for r in app.router.routes()}
    assert "GET" not in methods


def test_custom_max_body_size():
    app = make_app(max_body_size=1234)
    assert app._client_max_size == 1234


def test_default_max_body_size_positive():
    app = make_app()
    assert app._client_max_size > 0


def test_has_cors_middleware():
    app = make_app(cors_allow_origins=("http://example.com",))
    assert len(app.middlewares) == 1


def test_each_call_returns_new_app():
    assert make_app() is not make_app()


def test_empty_cors_origins():
    app = make_app(cors_allow_origins=())
    assert isinstance(app, web.Application)


def test_positional_arguments_not_allowed():
    with pytest.raises(TypeError):
        make_app(("http://example.com",))


def test_unhashable_origin_raises():
    with pytest.raises(TypeError):
        make_app(cors_allow_origins=(["not", "hashable"],))
