import pytest
from pydantic.json_schema import models_json_schema
from pydantic import BaseModel


class User(BaseModel):
    id: int
    name: str


class Item(BaseModel):
    owner: User
    price: float


def test_models_json_schema_multiple_models():
    schemas_map, top_schema = models_json_schema(
        [(User, "validation"), (Item, "serialization")],
        title="Combined",
        description="All schemas",
    )
    assert (User, "validation") in schemas_map
    assert (Item, "serialization") in schemas_map
    assert top_schema["title"] == "Combined"
    assert top_schema["description"] == "All schemas"
    assert "$defs" in top_schema


def test_models_json_schema_empty():
    schemas_map, top_schema = models_json_schema([])
    assert schemas_map == {}
    assert top_schema == {}
