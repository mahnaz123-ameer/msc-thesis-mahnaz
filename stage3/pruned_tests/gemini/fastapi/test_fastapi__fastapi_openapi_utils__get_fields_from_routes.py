import pytest
from fastapi import FastAPI, Query
from fastapi.openapi.utils import get_fields_from_routes


def test_get_fields_from_routes_empty():
    assert get_fields_from_routes([]) == []


def test_get_fields_from_routes_collects_params_and_responses():
    app = FastAPI()

    @app.get("/items", response_model=list[str])
    def read_items(q: str = Query(...)):
        return [q]

    @app.get("/hidden", include_in_schema=False)
    def hidden(x: int = Query(...)):
        return x

    fields = get_fields_from_routes(app.routes)
    names = {f.name for f in fields}
    assert "q" in names
    assert "x" not in names
