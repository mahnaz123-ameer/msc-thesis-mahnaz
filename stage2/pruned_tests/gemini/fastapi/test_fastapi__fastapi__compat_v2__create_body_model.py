from typing import Sequence
import pytest
from pydantic import BaseModel, ConfigDict, Field, create_model
from pydantic.fields import FieldInfo

from fastapi._compat.v2 import create_body_model


class DummyModelField:
    def __init__(self, name: str, annotation: Any, field_info: FieldInfo):
        self.name = name
        self.annotation = annotation
        self.field_info = field_info


def test_create_body_model_normal():
    field_info = FieldInfo(annotation=str, default="default_val")
    # For compatibility, ModelField in this context usually expects an object with name, annotation, and field_info
    field = DummyModelField(name="username", annotation=str, field_info=field_info)
    
    BodyModel = create_body_model(fields=[field], model_name="TestBodyModel")
    
    assert issubclass(BodyModel, BaseModel)
    assert "username" in BodyModel.model_fields
    
    # Test instantiation
    instance = BodyModel(username="alice")
    assert instance.username == "alice"

    # Test default value
    instance_default = BodyModel()
    assert instance_default.username == "default_val"


def test_create_body_model_multiple_fields():
    f1 = DummyModelField(name="id", annotation=int, field_info=FieldInfo(annotation=int))
    f2 = DummyModelField(name="tags", annotation=list[str], field_info=FieldInfo(annotation=list[str], default=[]))

    BodyModel = create_body_model(fields=[f1, f2], model_name="MultiFieldModel")

    assert "id" in BodyModel.model_fields
    assert "tags" in BodyModel.model_fields

    instance = BodyModel(id=1, tags=["a", "b"])
    assert instance.id == 1
    assert instance.tags == ["a", "b"]


def test_create_body_model_with_config():
    field = DummyModelField(name="value", annotation=int, field_info=FieldInfo(annotation=int))
    config = ConfigDict(str_to_lower=True, extra="allow")

    BodyModel = create_body_model(fields=[field], model_name="ConfigModel", config=config)

    assert BodyModel.model_config.get("extra") == "allow"


def test_create_body_model_empty_fields():
    BodyModel = create_body_model(fields=[], model_name="EmptyModel")

    assert issubclass(BodyModel, BaseModel)
    assert len(BodyModel.model_fields) == 0

    instance = BodyModel()
    assert isinstance(instance, BaseModel)


def test_create_body_model_invalid_inputs():
    # Passing something that is not a valid sequence/iterable of fields should raise an error
    with pytest.raises(TypeError):
        create_body_model(fields=None, model_name="InvalidModel")  # type: ignore

    # Passing invalid field structure where name or field_info lacks attributes
    with pytest.raises(AttributeError):
        create_body_model(fields=["not_a_field"], model_name="InvalidFieldModel")  # type: ignore
