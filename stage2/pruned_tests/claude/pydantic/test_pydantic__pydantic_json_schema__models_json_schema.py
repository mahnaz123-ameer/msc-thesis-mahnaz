from typing import List, Optional

import pytest

from pydantic.json_schema import models_json_schema
from pydantic import BaseModel, Field
from pydantic.dataclasses import dataclass


class Item(BaseModel):
    name: str
    price: float


class Order(BaseModel):
    id: int
    items: List[Item]


def test_single_model_validation_mode():
    schemas_map, top = models_json_schema([(Item, "validation")])
    assert (Item, "validation") in schemas_map
    assert schemas_map[(Item, "validation")] == {"$ref": "#/$defs/Item"}
    assert "Item" in top["$defs"]
    assert set(top["$defs"]["Item"]["properties"]) == {"name", "price"}


def test_multiple_models():
    schemas_map, top = models_json_schema([(Item, "validation"), (Order, "validation")])
    assert set(schemas_map) == {(Item, "validation"), (Order, "validation")}
    assert {"Item", "Order"} <= set(top["$defs"])


def test_nested_ref_in_definitions():
    _, top = models_json_schema([(Order, "validation")])
    items = top["$defs"]["Order"]["properties"]["items"]
    assert items["items"] == {"$ref": "#/$defs/Item"}


def test_title_and_description():
    _, top = models_json_schema([(Item, "validation")], title="My API", description="desc")
    assert top["title"] == "My API"
    assert top["description"] == "desc"


def test_empty_title_and_description_omitted():
    _, top = models_json_schema([(Item, "validation")], title="", description="")
    assert "title" not in top
    assert "description" not in top


def test_no_title_by_default():
    _, top = models_json_schema([(Item, "validation")])
    assert "title" not in top
    assert "description" not in top


def test_empty_models_list():
    schemas_map, top = models_json_schema([])
    assert schemas_map == {}
    assert top == {}


def test_custom_ref_template():
    schemas_map, top = models_json_schema(
        [(Item, "validation")], ref_template="#/components/schemas/{model}"
    )
    assert schemas_map[(Item, "validation")] == {"$ref": "#/components/schemas/Item"}
    assert "Item" in top["$defs"]


def test_by_alias():
    class Aliased(BaseModel):
        x: int = Field(alias="X")

    _, top = models_json_schema([(Aliased, "validation")], by_alias=True)
    assert "X" in top["$defs"]["Aliased"]["properties"]
    _, top2 = models_json_schema([(Aliased, "validation")], by_alias=False)
    assert "x" in top2["$defs"]["Aliased"]["properties"]


def test_validation_and_serialization_modes():
    class WithComputed(BaseModel):
        a: int

    schemas_map, top = models_json_schema(
        [(WithComputed, "validation"), (WithComputed, "serialization")]
    )
    assert (WithComputed, "validation") in schemas_map
    assert (WithComputed, "serialization") in schemas_map


def test_pydantic_dataclass():
    @dataclass
    class DC:
        a: int

    schemas_map, top = models_json_schema([(DC, "validation")])
    assert (DC, "validation") in schemas_map
    assert "DC" in top["$defs"]


def test_union_format_primitive_type_array():
    class U(BaseModel):
        v: Optional[int]

    _, top = models_json_schema([(U, "validation")], union_format="primitive_type_array")
    assert top["$defs"]["U"]["properties"]["v"]["type"] == ["integer", "null"]


def test_union_format_default_any_of():
    class U2(BaseModel):
        v: Optional[int]

    _, top = models_json_schema([(U2, "validation")])
    assert "anyOf" in top["$defs"]["U2"]["properties"]["v"]


def test_required_fields_listed():
    _, top = models_json_schema([(Item, "validation")])
    assert set(top["$defs"]["Item"]["required"]) == {"name", "price"}


def test_non_model_raises():
    with pytest.raises(AttributeError):
        models_json_schema([(int, "validation")])


def test_bad_tuple_shape_raises():
    with pytest.raises((ValueError, TypeError)):
        models_json_schema([Item])
