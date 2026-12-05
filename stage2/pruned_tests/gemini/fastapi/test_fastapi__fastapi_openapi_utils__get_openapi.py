import pytest
from fastapi import FastAPI
from fastapi.openapi.utils import get_openapi


def test_get_openapi_minimal():
    schema = get_openapi(title="Test API", version="1.0.0", routes=[])
    assert schema["openapi"] == "3.1.0"
    assert schema["info"] == {"title": "Test API", "version": "1.0.0"}
    assert schema["paths"] == {}


def test_get_openapi_with_routes_and_metadata():
    app = FastAPI()

    @app.get("/hello")
    def hello() -> dict[str, str]:
        return {"msg": "hi"}

    schema = get_openapi(
        title="Full API",
        version="2.0.0",
        summary="Short summary",
        description="Longer description",
        routes=app.routes,
        tags=[{"name": "greet"}],
        servers=[{"url": "https://example.com"}],
        terms_of_service="https://example.com/tos",
        contact={"name": "Support"},
        license_info={"name": "MIT"},
        external_docs={"url": "https://example.com/docs"},
    )
    assert schema["info"]["summary"] == "Short summary"
    assert schema["info"]["description"] == "Longer description"
    assert schema["info"]["termsOfService"] == "https://example.com/tos"
    assert schema["info"]["contact"] == {"name": "Support"}
    assert schema["info"]["license"] == {"name": "MIT"}
    assert "/hello" in schema["paths"]
    assert schema["tags"] == [{"name": "greet"}]
    assert schema["servers"] == [{"url": "https://example.com"}]
    assert schema["externalDocs"] == {"url": "https://example.com/docs"}
