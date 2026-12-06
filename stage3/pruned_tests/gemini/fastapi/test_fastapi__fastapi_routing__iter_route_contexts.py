import pytest
from fastapi import FastAPI
from fastapi.routing import iter_route_contexts
from fastapi.routing import RouteContext


def test_iter_route_contexts_empty():
    assert list(iter_route_contexts([])) == []


def test_iter_route_contexts_with_api_routes():
    app = FastAPI()

    @app.get("/items")
    def read_items():
        return []

    contexts = list(iter_route_contexts(app.routes))
    assert len(contexts) == len(app.routes)
    assert all(isinstance(c, RouteContext) for c in contexts)


def test_iter_route_contexts_preserves_existing_route_context():
    app = FastAPI()

    @app.get("/ping")
    def ping():
        return {"ok": True}

    existing = RouteContext(app.routes[-1])
    contexts = list(iter_route_contexts([existing]))
    assert contexts == [existing]


def test_iter_route_contexts_invalid_input():
    with pytest.raises(TypeError):
        list(iter_route_contexts(None))  # type: ignore[arg-type]
