from typing import List

import pytest
from fastapi import APIRouter, FastAPI
from pydantic import BaseModel

from fastapi.openapi.utils import get_fields_from_routes


class ItemIn(BaseModel):
    name: str


class ItemOut(BaseModel):
    id: int
    name: str


def _names(fields):
    return [f.name for f in fields]


def test_empty_routes():
    assert get_fields_from_routes([]) == []


def test_app_without_user_routes_only_has_no_fields():
    app = FastAPI(openapi_url=None, docs_url=None, redoc_url=None)
    assert get_fields_from_routes(app.routes) == []


def test_query_param_collected():
    app = FastAPI()

    @app.get("/items")
    def read(q: str, limit: int = 10):
        return {}

    names = _names(get_fields_from_routes(app.routes))
    assert "q" in names
    assert "limit" in names


def test_path_param_collected():
    app = FastAPI()

    @app.get("/items/{item_id}")
    def read(item_id: int):
        return {}

    assert "item_id" in _names(get_fields_from_routes(app.routes))


def test_body_and_response_fields():
    app = FastAPI()

    @app.post("/items", response_model=ItemOut)
    def create(item: ItemIn):
        return {"id": 1, "name": item.name}

    fields = get_fields_from_routes(app.routes)
    types = [f.field_info.annotation for f in fields]
    assert ItemIn in types
    assert ItemOut in types


def test_body_comes_before_response_and_params():
    app = FastAPI()

    @app.post("/items/{x}", response_model=ItemOut)
    def create(x: int, item: ItemIn):
        return {"id": 1, "name": "a"}

    fields = get_fields_from_routes(app.routes)
    types = [f.field_info.annotation for f in fields]
    assert types.index(ItemIn) < types.index(ItemOut)
    assert _names(fields)[-1] == "x"


def test_excluded_routes_skipped():
    app = FastAPI()

    @app.get("/hidden", include_in_schema=False)
    def hidden(secret: str):
        return {}

    assert "secret" not in _names(get_fields_from_routes(app.routes))


def test_additional_responses_model():
    app = FastAPI()

    class Err(BaseModel):
        detail: str

    @app.get("/x", responses={404: {"model": Err}})
    def x():
        return {}

    types = [f.field_info.annotation for f in get_fields_from_routes(app.routes)]
    assert Err in types


def test_included_router_routes():
    router = APIRouter()

    @router.get("/r")
    def r(token: str):
        return {}

    app = FastAPI()
    app.include_router(router, prefix="/p")
    assert "token" in _names(get_fields_from_routes(app.routes))


def test_callbacks_included():
    cb_router = APIRouter()

    @cb_router.post("/cb")
    def cb(body: ItemIn):
        pass

    app = FastAPI()

    @app.post("/main", callbacks=cb_router.routes)
    def main():
        return {}

    types = [f.field_info.annotation for f in get_fields_from_routes(app.routes)]
    assert ItemIn in types


def test_multiple_routes_accumulate():
    app = FastAPI()

    @app.get("/a")
    def a(p1: int):
        return {}

    @app.get("/b")
    def b(p2: int):
        return {}

    names = _names(get_fields_from_routes(app.routes))
    assert "p1" in names and "p2" in names


def test_list_response_model():
    app = FastAPI()

    @app.get("/list", response_model=List[ItemOut])
    def lst():
        return []

    fields = get_fields_from_routes(app.routes)
    assert len(fields) >= 1


def test_invalid_routes_type_raises():
    with pytest.raises(TypeError):
        get_fields_from_routes(None)
