from typing import List

import pytest

from pydantic.fields import Field
from pydantic import BaseModel, ValidationError
from pydantic.fields import FieldInfo


def test_returns_field_info():
    assert isinstance(Field(), FieldInfo)


def test_default_value_used():
    class M(BaseModel):
        x: int = Field(5)

    assert M().x == 5


def test_ellipsis_means_required():
    class M(BaseModel):
        x: int = Field(...)

    with pytest.raises(ValidationError):
        M()
    assert M(x=1).x == 1


def test_default_factory():
    class M(BaseModel):
        x: List[int] = Field(default_factory=list)

    a, b = M(), M()
    a.x.append(1)
    assert b.x == []


def test_default_and_default_factory_conflict():
    with pytest.raises(TypeError):
        Field(1, default_factory=lambda: 2)


def test_alias_validation_and_dump():
    class M(BaseModel):
        name: str = Field(alias="fullName")

    m = M(fullName="Alice")
    assert m.name == "Alice"
    assert m.model_dump(by_alias=True) == {"fullName": "Alice"}


def test_alias_required_for_input():
    class M(BaseModel):
        name: str = Field(alias="fullName")

    with pytest.raises(ValidationError):
        M(name="Alice")


def test_gt_lt_constraints():
    class M(BaseModel):
        x: int = Field(gt=0, lt=10)

    assert M(x=5).x == 5
    with pytest.raises(ValidationError):
        M(x=0)
    with pytest.raises(ValidationError):
        M(x=10)


def test_ge_le_boundaries_inclusive():
    class M(BaseModel):
        x: int = Field(ge=0, le=10)

    assert M(x=0).x == 0
    assert M(x=10).x == 10
    with pytest.raises(ValidationError):
        M(x=-1)
    with pytest.raises(ValidationError):
        M(x=11)


def test_multiple_of():
    class M(BaseModel):
        x: int = Field(multiple_of=3)

    assert M(x=9).x == 9
    with pytest.raises(ValidationError):
        M(x=10)


def test_string_length_constraints():
    class M(BaseModel):
        s: str = Field(min_length=2, max_length=4)

    assert M(s="abc").s == "abc"
    with pytest.raises(ValidationError):
        M(s="a")
    with pytest.raises(ValidationError):
        M(s="abcde")


def test_pattern_constraint():
    class M(BaseModel):
        s: str = Field(pattern=r"^\d+$")

    assert M(s="123").s == "123"
    with pytest.raises(ValidationError):
        M(s="12a")


def test_strict_field():
    class M(BaseModel):
        x: int = Field(strict=True)

    assert M(x=1).x == 1
    with pytest.raises(ValidationError):
        M(x="1")


def test_title_description_examples_in_schema():
    class M(BaseModel):
        x: int = Field(title="X Title", description="desc", examples=[1, 2])

    prop = M.model_json_schema()["properties"]["x"]
    assert prop["title"] == "X Title"
    assert prop["description"] == "desc"
    assert prop["examples"] == [1, 2]


def test_json_schema_extra():
    class M(BaseModel):
        x: int = Field(json_schema_extra={"foo": "bar"})

    assert M.model_json_schema()["properties"]["x"]["foo"] == "bar"


def test_exclude_field_from_dump():
    class M(BaseModel):
        a: int
        secret: str = Field("s", exclude=True)

    assert M(a=1).model_dump() == {"a": 1}


def test_frozen_field():
    class M(BaseModel):
        x: int = Field(1, frozen=True)

    m = M()
    with pytest.raises(ValidationError):
        m.x = 2


def test_repr_false_hides_field():
    class M(BaseModel):
        a: int = 1
        hidden: int = Field(2, repr=False)

    assert "hidden" not in repr(M())


def test_validate_default():
    class M(BaseModel):
        x: int = Field("not int", validate_default=True)

    with pytest.raises(ValidationError):
        M()


def test_default_not_validated_by_default():
    class M(BaseModel):
        x: int = Field("not int")

    assert M().x == "not int"


def test_serialization_alias():
    class M(BaseModel):
        x: int = Field(serialization_alias="X")

    assert M(x=1).model_dump(by_alias=True) == {"X": 1}


def test_validation_alias():
    class M(BaseModel):
        x: int = Field(validation_alias="inputX")

    assert M(inputX=3).x == 3


def test_field_info_attributes():
    info = Field(3, description="d", title="t")
    assert info.default == 3
    assert info.description == "d"
    assert info.title == "t"


def test_coerce_numbers_to_str():
    class M(BaseModel):
        s: str = Field(coerce_numbers_to_str=True)

    assert M(s=5).s == "5"
