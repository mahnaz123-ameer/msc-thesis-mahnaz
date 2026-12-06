from typing import Any

import pytest
from pydantic import BaseModel

from pydantic.functional_serializers import model_serializer


def test_bare_decorator_plain_serializer():
    class Model(BaseModel):
        a: int

        @model_serializer
        def ser(self) -> dict[str, Any]:
            return {"value": self.a * 2}

    assert Model(a=2).model_dump() == {"value": 4}


def test_decorator_with_parentheses():
    class Model(BaseModel):
        a: int

        @model_serializer()
        def ser(self) -> dict[str, Any]:
            return {"a_str": str(self.a)}

    assert Model(a=5).model_dump() == {"a_str": "5"}


def test_plain_serializer_can_return_non_dict():
    class Model(BaseModel):
        a: int

        @model_serializer
        def ser(self) -> int:
            return self.a

    assert Model(a=7).model_dump() == 7


def test_plain_serializer_used_for_json():
    class Model(BaseModel):
        a: int

        @model_serializer
        def ser(self) -> dict[str, Any]:
            return {"x": self.a}

    assert Model(a=1).model_dump_json() == '{"x":1}'


def test_serializer_with_info_argument():
    class Model(BaseModel):
        a: int

        @model_serializer
        def ser(self, info) -> dict[str, Any]:
            return {"a": self.a, "mode": info.mode}

    assert Model(a=1).model_dump() == {"a": 1, "mode": "python"}
    assert Model(a=1).model_dump(mode="json") == {"a": 1, "mode": "json"}


def test_wrap_mode_serializer():
    class Model(BaseModel):
        a: int
        b: str

        @model_serializer(mode="wrap")
        def ser(self, handler) -> dict[str, Any]:
            data = handler(self)
            data["extra"] = True
            return data

    assert Model(a=1, b="x").model_dump() == {"a": 1, "b": "x", "extra": True}


def test_when_used_json_only_affects_json():
    class Model(BaseModel):
        a: int

        @model_serializer(when_used="json")
        def ser(self) -> dict[str, Any]:
            return {"json_a": self.a}

    assert Model(a=3).model_dump() == {"a": 3}
    assert Model(a=3).model_dump(mode="json") == {"json_a": 3}


def test_nested_model_uses_serializer():
    class Inner(BaseModel):
        v: int

        @model_serializer
        def ser(self) -> str:
            return f"inner-{self.v}"

    class Outer(BaseModel):
        inner: Inner

    assert Outer(inner=Inner(v=1)).model_dump() == {"inner": "inner-1"}


def test_exception_in_serializer_propagates():
    class Model(BaseModel):
        a: int

        @model_serializer
        def ser(self) -> dict[str, Any]:
            raise ValueError("boom")

    with pytest.raises(Exception):
        Model(a=1).model_dump()
