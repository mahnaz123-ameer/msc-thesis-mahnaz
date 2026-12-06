import pytest
from fastapi import FastAPI, Query
from fastapi.dependencies.utils import request_params_to_args
from fastapi.routing import APIRoute


def test_request_params_to_args_empty_fields():
    values, errors = request_params_to_args([], {"a": "1"})
    assert values == {}
    assert errors == []


def test_request_params_to_args_valid_and_invalid():
    app = FastAPI()

    @app.get("/items")
    def read_items(limit: int = Query(10), q: str | None = Query(None)):
        return {"limit": limit, "q": q}

    route = next(r for r in app.routes if isinstance(r, APIRoute))
    fields = route.dependant.query_params

    values, errors = request_params_to_args(fields, {"limit": "25", "q": "abc"})
    assert errors == []
    assert values == {"limit": 25, "q": "abc"}

    values_err, errors_err = request_params_to_args(fields, {"limit": "not_int"})
    assert len(errors_err) == 1
    assert "limit" not in values_err
