import asyncio
from dataclasses import dataclass
import pytest
from fastapi import FastAPI
from fastapi.exceptions import ResponseValidationError
from fastapi.routing import serialize_response
from fastapi.routing import APIRoute


def test_serialize_response_without_field_uses_jsonable_encoder():
    @dataclass
    class Item:
        name: str
        count: int

    result = asyncio.run(serialize_response(response_content=Item(name="a", count=2)))
    assert result == {"name": "a", "count": 2}


def test_serialize_response_with_valid_field():
    app = FastAPI()

    @app.get("/items", response_model=dict[str, int])
    def get_items():
        return {"a": 1}

    route = next(r for r in app.routes if isinstance(r, APIRoute))
    result = asyncio.run(
        serialize_response(field=route.response_field, response_content={"a": "1"})
    )
    assert result == {"a": 1}


def test_serialize_response_with_sync_threadpool_branch():
    app = FastAPI()

    @app.get("/items", response_model=int)
    def get_count():
        return 1

    route = next(r for r in app.routes if isinstance(r, APIRoute))
    result = asyncio.run(
        serialize_response(
            field=route.response_field,
            response_content="42",
            is_coroutine=False,
        )
    )
    assert result == 42


def test_serialize_response_invalid_content_raises_validation_error():
    app = FastAPI()

    @app.get("/items", response_model=int)
    def get_count():
        return 1

    route = next(r for r in app.routes if isinstance(r, APIRoute))
    with pytest.raises(ResponseValidationError):
        asyncio.run(
            serialize_response(
                field=route.response_field,
                response_content="not-an-int",
            )
        )
