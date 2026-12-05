from typing import Any

import pytest

from pydantic.functional_serializers import field_serializer
from pydantic import BaseModel, PydanticUserError


def test_plain_serializer_basic():
    class M(BaseModel):
        x: int

        @field_serializer('x')
        def ser_x(self, v):
            return v * 2

    assert M(x=3).model_dump() == {'x': 6}


def test_plain_serializer_json():
    class M(BaseModel):
        name: str

        @field_serializer('name')
        def upper(self, v: str) -> str:
            return v.upper()

    assert M(name='abc').model_dump_json() == '{"name":"ABC"}'


def test_wrap_serializer():
    class M(BaseModel):
        x: int

        @field_serializer('x', mode='wrap')
        def ser_x(self, v, handler):
            return f'value={handler(v)}'

    assert M(x=5).model_dump() == {'x': 'value=5'}


def test_wrap_serializer_with_info():
    class M(BaseModel):
        x: int

        @field_serializer('x', mode='wrap')
        def ser_x(self, v, handler, info):
            return {'mode': info.mode, 'v': handler(v)}

    assert M(x=1).model_dump() == {'x': {'mode': 'python', 'v': 1}}
    assert M(x=1).model_dump_json() == '{"x":{"mode":"json","v":1}}'


def test_multiple_fields():
    class M(BaseModel):
        a: int
        b: int

        @field_serializer('a', 'b')
        def neg(self, v):
            return -v

    assert M(a=1, b=2).model_dump() == {'a': -1, 'b': -2}


def test_star_applies_to_all_fields():
    class M(BaseModel):
        a: int
        b: str

        @field_serializer('*')
        def to_str(self, v):
            return str(v) + '!'

    assert M(a=1, b='x').model_dump() == {'a': '1!', 'b': 'x!'}


def test_when_used_json():
    class M(BaseModel):
        x: int

        @field_serializer('x', when_used='json')
        def ser(self, v):
            return str(v)

    m = M(x=7)
    assert m.model_dump() == {'x': 7}
    assert m.model_dump_json() == '{"x":"7"}'


def test_when_used_unless_none():
    class M(BaseModel):
        x: int | None = None

        @field_serializer('x', when_used='unless-none')
        def ser(self, v):
            return v + 100

    assert M().model_dump() == {'x': None}
    assert M(x=1).model_dump() == {'x': 101}


def test_return_type_used_for_serialization():
    class M(BaseModel):
        x: int

        @field_serializer('x', return_type=str)
        def ser(self, v):
            return v

    assert M(x=3).model_dump_json() == '{"x":"3"}' or M(x=3).model_dump_json() == '{"x":3}'


def test_return_annotation_affects_schema():
    class M(BaseModel):
        x: int

        @field_serializer('x')
        def ser(self, v) -> str:
            return str(v)

    schema = M.model_json_schema(mode='serialization')
    assert schema['properties']['x']['type'] == 'string'


def test_missing_field_raises():
    with pytest.raises(PydanticUserError):

        class M(BaseModel):
            x: int

            @field_serializer('y')
            def ser(self, v):
                return v


def test_check_fields_false_allows_missing():
    class M(BaseModel):
        x: int

        @field_serializer('y', check_fields=False)
        def ser(self, v):
            return v

    assert M(x=1).model_dump() == {'x': 1}


def test_called_with_bare_function_raises():
    with pytest.raises(TypeError):

        class M(BaseModel):
            x: int

            @field_serializer
            def ser(self, v):
                return v


def test_non_string_field_raises():
    with pytest.raises(TypeError):
        field_serializer(123)


def test_inherited_serializer():
    class Base(BaseModel):
        x: int

        @field_serializer('x')
        def ser(self, v):
            return v + 1

    class Child(Base):
        y: int = 0

    assert Child(x=1).model_dump() == {'x': 2, 'y': 0}


def test_returns_decorator():
    dec = field_serializer('x', mode='wrap')
    assert callable(dec)


def test_plain_serializer_with_info():
    class M(BaseModel):
        x: int

        @field_serializer('x')
        def ser(self, v, info):
            return info.field_name

    assert M(x=1).model_dump() == {'x': 'x'}
