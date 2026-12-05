import pytest
from pydantic.functional_serializers import field_serializer
from pydantic import BaseModel


def test_field_serializer_plain_and_json_only():
    class M(BaseModel):
        tags: set[str]

        @field_serializer("tags", when_used="json")
        def ser_tags(self, v: set[str]):
            return sorted(v)

    m = M(tags={"b", "a"})
    assert m.model_dump() == {"tags": {"a", "b"}}
    assert m.model_dump_json() == '{"tags":["a","b"]}'


def test_field_serializer_wrap_mode_multiple_fields():
    class M(BaseModel):
        a: int
        b: int

        @field_serializer("a", "b", mode="wrap")
        def ser_wrap(self, v, nxt):
            return nxt(v) * 10

    m = M(a=2, b=3)
    assert m.model_dump() == {"a": 20, "b": 30}


def test_field_serializer_missing_field_raises():
    with pytest.raises(Exception):
        class M(BaseModel):
            a: int

            @field_serializer("nonexistent")
            def ser(self, v):
                return v
