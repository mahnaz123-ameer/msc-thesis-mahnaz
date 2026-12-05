from typing import Optional

import pytest
from fastapi import APIRouter, FastAPI, Query
from pydantic import BaseModel

from fastapi.openapi.utils import get_openapi


class Item(BaseModel):
    name: str
    price: Optional[float] = None


def _app():
    app = FastAPI()

    @app.get("/items/{item_id}", response_model=Item, tags=["items"])
    def read_item(item_id: int, q: Optional[str] = Query(default=None)):
        return {"name": "x"}

    @app.post("/items", response_model=Item)
    def create_item(item: Item):
        return item

    return app


def test_minimal_schema_no_routes():
    schema = get_openapi(title="T", version="1.0", routes=[])
    assert schema["openapi"] == "3.1.0"
    assert schema["info"] == {"title": "T", "version": "1.0"}
    assert schema["paths"] == {}
    assert "components" not in schema


def test_custom_openapi_version():
    schema = get_openapi(title="T", version="1", openapi_version="3.0.2", routes=[])
    assert schema["openapi"] == "3.0.2"


def test_info_optional_fields():
    schema = get_openapi(
        title="T",
        version="1",
        summary="sum",
        description="desc",
        terms_of_service="https://example.com/tos",
        contact={"name": "Me", "email": "me@example.com"},
        license_info={"name": "MIT"},
        routes=[],
    )
    info = schema["info"]
    assert info["summary"] == "sum"
    assert info["description"] == "desc"
    assert info["termsOfService"] == "https://example.com/tos"
    assert info["contact"]["name"] == "Me"
    assert info["license"]["name"] == "MIT"


def test_empty_optional_values_omitted():
    schema = get_openapi(title="T", version="1", summary="", description="", routes=[], tags=[], servers=[])
    assert "summary" not in schema["info"]
    assert "description" not in schema["info"]
    assert "tags" not in schema
    assert "servers" not in schema


def test_servers_tags_external_docs():
    schema = get_openapi(
        title="T",
        version="1",
        routes=[],
        servers=[{"url": "https://api.example.com"}],
        tags=[{"name": "items", "description": "Item ops"}],
        external_docs={"url": "https://docs.example.com"},
    )
    assert schema["servers"][0]["url"] == "https://api.example.com"
    assert schema["tags"] == [{"name": "items", "description": "Item ops"}]
    assert schema["externalDocs"]["url"] == "https://docs.example.com"


def test_paths_generated_from_routes():
    app = _app()
    schema = get_openapi(title="T", version="1", routes=app.routes)
    assert "/items/{item_id}" in schema["paths"]
    assert "get" in schema["paths"]["/items/{item_id}"]
    assert "post" in schema["paths"]["/items"]


def test_operation_parameters():
    app = _app()
    schema = get_openapi(title="T", version="1", routes=app.routes)
    params = schema["paths"]["/items/{item_id}"]["get"]["parameters"]
    names = {p["name"]: p for p in params}
    assert names["item_id"]["in"] == "path"
    assert names["item_id"]["required"] is True
    assert names["q"]["in"] == "query"


def test_components_schemas_include_model_and_validation_errors():
    app = _app()
    schema = get_openapi(title="T", version="1", routes=app.routes)
    schemas = schema["components"]["schemas"]
    assert "Item" in schemas
    assert "HTTPValidationError" in schemas
    assert "ValidationError" in schemas
    assert list(schemas) == sorted(schemas)


def test_route_tags_in_operation():
    app = _app()
    schema = get_openapi(title="T", version="1", routes=app.routes)
    assert schema["paths"]["/items/{item_id}"]["get"]["tags"] == ["items"]


def test_excluded_route_not_in_paths():
    app = FastAPI()

    @app.get("/hidden", include_in_schema=False)
    def hidden():
        return {}

    schema = get_openapi(title="T", version="1", routes=app.routes)
    assert "/hidden" not in schema["paths"]


def test_webhooks():
    app = FastAPI()

    @app.webhooks.post("new-item")
    def new_item(body: Item):
        pass

    schema = get_openapi(title="T", version="1", routes=app.routes, webhooks=app.webhooks.routes)
    assert "webhooks" in schema
    assert "new-item" in schema["webhooks"]
    assert "Item" in schema["components"]["schemas"]


def test_separate_input_output_schemas_false():
    app = _app()
    schema = get_openapi(title="T", version="1", routes=app.routes, separate_input_output_schemas=False)
    schemas = schema["components"]["schemas"]
    assert "Item" in schemas
    assert "Item-Input" not in schemas


def test_router_routes():
    router = APIRouter()

    @router.get("/ping")
    def ping():
        return "pong"

    schema = get_openapi(title="T", version="1", routes=router.routes)
    assert "/ping" in schema["paths"]


def test_result_matches_app_openapi():
    app = _app()
    schema = get_openapi(title=app.title, version=app.version, routes=app.routes)
    assert schema["paths"] == app.openapi()["paths"]


def test_missing_required_kwargs_raises():
    with pytest.raises(TypeError):
        get_openapi(title="T", routes=[])
    with pytest.raises(TypeError):
        get_openapi("T", "1", routes=[])
