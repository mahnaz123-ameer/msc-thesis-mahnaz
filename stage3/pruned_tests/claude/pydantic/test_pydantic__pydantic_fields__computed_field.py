from functools import cached_property

import pytest

from pydantic.fields import computed_field
from pydantic import BaseModel


def test_computed_field_in_dump():
    class Rect(BaseModel):
        w: int
        h: int

        @computed_field
        @property
        def area(self) -> int:
            return self.w * self.h

    r = Rect(w=2, h=3)
    assert r.area == 6
    assert r.model_dump() == {"w": 2, "h": 3, "area": 6}


def test_computed_field_without_property_decorator():
    class M(BaseModel):
        x: int

        @computed_field
        def double(self) -> int:
            return self.x * 2

    m = M(x=4)
    assert m.double == 8
    assert m.model_dump()["double"] == 8


def test_computed_field_with_arguments_alias():
    class M(BaseModel):
        x: int

        @computed_field(alias="Doubled")
        @property
        def doubled(self) -> int:
            return self.x * 2

    assert M(x=1).model_dump(by_alias=True) == {"x": 1, "Doubled": 2}


def test_computed_field_in_json():
    class M(BaseModel):
        x: int

        @computed_field
        @property
        def y(self) -> str:
            return str(self.x)

    assert M(x=7).model_dump_json() == '{"x":7,"y":"7"}'


def test_computed_field_in_serialization_schema():
    class M(BaseModel):
        x: int

        @computed_field
        @property
        def y(self) -> int:
            return self.x

    schema = M.model_json_schema(mode="serialization")
    assert "y" in schema["properties"]
    assert schema["properties"]["y"].get("readOnly") is True
    validation_schema = M.model_json_schema(mode="validation")
    assert "y" not in validation_schema["properties"]


def test_computed_field_registered_on_model():
    class M(BaseModel):
        x: int

        @computed_field
        @property
        def y(self) -> int:
            return self.x

    assert "y" in M.model_computed_fields


def test_computed_field_not_accepted_as_input():
    class M(BaseModel):
        x: int

        @computed_field
        @property
        def y(self) -> int:
            return 100

    m = M(x=1, y=5)
    assert m.y == 100


def test_cached_property_computed_field():
    calls = []

    class M(BaseModel):
        x: int

        @computed_field
        @cached_property
        def y(self) -> int:
            calls.append(1)
            return self.x + 1

    m = M(x=1)
    assert m.y == 2
    assert m.y == 2
    assert len(calls) == 1


def test_computed_field_with_setter():
    class M(BaseModel):
        x: int

        @computed_field
        @property
        def y(self) -> int:
            return self.x * 2

        @y.setter
        def y(self, value: int) -> None:
            self.x = value // 2

    m = M(x=1)
    m.y = 10
    assert m.x == 5


def test_computed_field_repr_false():
    class M(BaseModel):
        x: int

        @computed_field(repr=False)
        @property
        def secret(self) -> int:
            return 42

    assert "secret" not in repr(M(x=1))


def test_computed_field_title_and_description():
    class M(BaseModel):
        x: int

        @computed_field(title="Why", description="desc")
        @property
        def y(self) -> int:
            return 1

    prop = M.model_json_schema(mode="serialization")["properties"]["y"]
    assert prop["title"] == "Why"
    assert prop["description"] == "desc"


def test_computed_field_exception_propagates_on_dump():
    class M(BaseModel):
        x: int

        @computed_field
        @property
        def bad(self) -> int:
            raise ValueError("boom")

    with pytest.raises(ValueError):
        M(x=1).model_dump()


def test_computed_field_returns_property_like():
    def f(self) -> int:
        return 1

    result = computed_field(property(f))
    assert result is not None
