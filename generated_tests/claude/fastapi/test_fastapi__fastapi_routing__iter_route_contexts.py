import types

import pytest
from fastapi import APIRouter, FastAPI
from fastapi.routing import APIRoute, RouteContext
from fastapi.routing import iter_route_contexts


def _endpoint():
    return {"ok": True}


def _route(path="/items"):
    return APIRoute(path, _endpoint, methods=["GET"])


def test_empty_sequence():
    assert list(iter_route_contexts([])) == []


def test_returns_iterator():
    result = iter_route_contexts([])
    assert isinstance(result, types.GeneratorType)


def test_single_route_wrapped():
    route = _route()
    result = list(iter_route_contexts([route]))
    assert len(result) == 1
    assert isinstance(result[0], RouteContext)


def test_multiple_routes_preserve_count():
    routes = [_route("/a"), _route("/b"), _route("/c")]
    result = list(iter_route_contexts(routes))
    assert len(result) == 3
    assert all(isinstance(r, RouteContext) for r in result)


def test_route_context_passed_through_unchanged():
    ctx = RouteContext(_route())
    result = list(iter_route_contexts([ctx]))
    assert result == [ctx] or result[0] is ctx
    assert result[0] is ctx


def test_mixed_routes_and_contexts():
    ctx = RouteContext(_route("/x"))
    route = _route("/y")
    result = list(iter_route_contexts([ctx, route]))
    assert len(result) == 2
    assert result[0] is ctx
    assert isinstance(result[1], RouteContext)


def test_wrapped_route_references_original():
    route = _route()
    (ctx,) = list(iter_route_contexts([route]))
    assert route in vars(ctx).values() or getattr(ctx, "route", None) is route


def test_app_routes():
    app = FastAPI()

    @app.get("/hello")
    def hello():
        return "hi"

    result = list(iter_route_contexts(app.router.routes))
    assert len(result) >= 1
    assert all(isinstance(r, RouteContext) for r in result)


def test_included_router_routes():
    router = APIRouter()

    @router.get("/one")
    def one():
        return 1

    @router.get("/two")
    def two():
        return 2

    result = list(iter_route_contexts(router.routes))
    assert len(result) == 2


def test_lazy_iteration():
    gen = iter_route_contexts([_route("/a"), _route("/b")])
    first = next(gen)
    assert isinstance(first, RouteContext)
    second = next(gen)
    assert isinstance(second, RouteContext)
    with pytest.raises(StopIteration):
        next(gen)


def test_none_raises():
    with pytest.raises(TypeError):
        list(iter_route_contexts(None))
