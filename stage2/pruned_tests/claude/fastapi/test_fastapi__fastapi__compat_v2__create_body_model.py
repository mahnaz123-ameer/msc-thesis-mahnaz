from types import SimpleNamespace

import pytest
from pydantic import BaseModel, ConfigDict, ValidationError
from pydantic.fields import FieldInfo

from fastapi._compat.v2 import create_body_model


def make_field(name, annotation, default=...):
    if default is ...:
        info = FieldInfo.from_annotation(annotation)
    else:
        info = FieldInfo.from_annotated_attribute(annotation, default)
    return SimpleNamespace(name=name, field_info=info)


def test_returns_base_model_subclass():
    Model = create_body_model(fields=[make_field("a", int)], model_name="Body_a")
    assert isinstance(Model, type)
    assert issubclass(Model, BaseModel)


def test_model_name_is_used():
    Model = create_body_model(fields=[make_field("a", int)], model_name="Body_create_item")
    assert Model.__name__ == "Body_create_item"


def test_fields_are_present():
    Model = create_body_model(
        fields=[make_field("name", str), make_field("price", float)],
        model_name="Body_item",
    )
    assert set(Model.model_fields) == {"name", "price"}


def test_field_annotations_preserved():
    Model = create_body_model(fields=[make_field("count", int)], model_name="M")
    assert Model.model_fields["count"].annotation is int


def test_validation_of_valid_data():
    Model = create_body_model(
        fields=[make_field("name", str), make_field("count", int)],
        model_name="M",
    )
    obj = Model(name="widget", count="3")
    assert obj.name == "widget"
    assert obj.count == 3


def test_required_field_missing_raises():
    Model = create_body_model(fields=[make_field("name", str)], model_name="M")
    with pytest.raises(ValidationError):
        Model()


def test_wrong_type_raises():
    Model = create_body_model(fields=[make_field("count", int)], model_name="M")
    with pytest.raises(ValidationError):
        Model(count="not a number")


def test_default_value_used():
    Model = create_body_model(fields=[make_field("limit", int, 10)], model_name="M")
    assert Model().limit == 10
    assert not Model.model_fields["limit"].is_required()


def test_empty_fields_creates_empty_model():
    Model = create_body_model(fields=[], model_name="Empty")
    assert Model.model_fields == {}
    assert Model().model_dump() == {}


def test_config_none_allows_extra_by_ignoring():
    Model = create_body_model(fields=[make_field("a", int)], model_name="M", config=None)
    obj = Model(a=1, b=2)
    assert obj.model_dump() == {"a": 1}


def test_config_is_applied():
    Model = create_body_model(
        fields=[make_field("a", int)],
        model_name="M",
        config=ConfigDict(extra="forbid"),
    )
    with pytest.raises(ValidationError):
        Model(a=1, b=2)


def test_nested_model_field():
    class Inner(BaseModel):
        x: int

    Model = create_body_model(fields=[make_field("inner", Inner)], model_name="Outer")
    obj = Model(inner={"x": 5})
    assert obj.inner.x == 5


def test_list_field():
    Model = create_body_model(fields=[make_field("tags", list[str])], model_name="M")
    assert Model(tags=["a", "b"]).tags == ["a", "b"]


def test_json_schema_title():
    Model = create_body_model(fields=[make_field("a", int)], model_name="Body_x")
    assert Model.model_json_schema()["title"] == "Body_x"


def test_arguments_are_keyword_only():
    with pytest.raises(TypeError):
        create_body_model([make_field("a", int)], "M")


def test_missing_model_name_raises():
    with pytest.raises(TypeError):
        create_body_model(fields=[make_field("a", int)])


def test_field_without_field_info_raises():
    with pytest.raises(AttributeError):
        create_body_model(fields=[SimpleNamespace(name="a")], model_name="M")
