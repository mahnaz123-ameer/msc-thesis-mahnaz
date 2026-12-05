from typing import List, Optional

import pytest

from pydantic.main import create_model
from pydantic import BaseModel, ValidationError, Field
from pydantic.errors import PydanticUserError


def test_creates_basemodel_subclass():
    M = create_model("M", x=(int, ...))
    assert issubclass(M, BaseModel)
    assert M.__name__ == "M"


def test_required_field():
    M = create_model("M", x=(int, ...))
    assert M(x=1).x == 1
    with pytest.raises(ValidationError):
        M()


def test_field_with_default():
    M = create_model("M", x=(int, 5))
    assert M().x == 5


def test_annotation_only_is_required():
    M = create_model("M", x=int)
    with pytest.raises(ValidationError):
        M()
    assert M(x="3").x == 3


def test_field_info_as_default():
    M = create_model("M", x=(int, Field(gt=0)))
    assert M(x=1).x == 1
    with pytest.raises(ValidationError):
        M(x=0)


def test_type_coercion_and_validation():
    M = create_model("M", x=(int, ...), names=(List[str], ...))
    m = M(x="10", names=["a"])
    assert m.x == 10
    with pytest.raises(ValidationError):
        M(x="abc", names=[])


def test_optional_field():
    M = create_model("M", x=(Optional[int], None))
    assert M().x is None


def test_model_fields_listed():
    M = create_model("M", a=(int, 1), b=(str, "x"))
    assert set(M.model_fields) == {"a", "b"}


def test_no_fields():
    M = create_model("Empty")
    assert M().model_dump() == {}


def test_base_model_inheritance():
    class Base(BaseModel):
        a: int = 1

    M = create_model("M", __base__=Base, b=(str, "x"))
    assert issubclass(M, Base)
    assert M().model_dump() == {"a": 1, "b": "x"}


def test_config():
    M = create_model("M", __config__={"extra": "forbid"}, x=(int, 1))
    with pytest.raises(ValidationError):
        M(y=2)


def test_config_and_base_conflict():
    class Base(BaseModel):
        pass

    with pytest.raises(PydanticUserError):
        create_model("M", __base__=Base, __config__={"extra": "forbid"})


def test_doc():
    M = create_model("M", __doc__="My doc")
    assert M.__doc__ == "My doc"


def test_module():
    M = create_model("M", __module__="my.module")
    assert M.__module__ == "my.module"


def test_qualname():
    M = create_model("M", __qualname__="Outer.M")
    assert M.__qualname__ == "Outer.M"


def test_validators_argument():
    from pydantic import field_validator

    def upper(cls, v):
        return v.upper()

    M = create_model(
        "M",
        name=(str, ...),
        __validators__={"upper": field_validator("name")(upper)},
    )
    assert M(name="abc").name == "ABC"


def test_model_dump_and_json():
    M = create_model("M", a=(int, 1))
    assert M().model_dump_json() == '{"a":1}'


def test_invalid_field_definition_tuple_too_long():
    with pytest.raises((PydanticUserError, TypeError)):
        create_model("M", x=(int, 1, 2))


def test_each_call_creates_distinct_class():
    A = create_model("Same", x=(int, 1))
    B = create_model("Same", x=(int, 1))
    assert A is not B
