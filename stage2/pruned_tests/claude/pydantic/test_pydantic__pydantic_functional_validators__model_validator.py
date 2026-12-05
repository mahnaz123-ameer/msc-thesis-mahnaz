from typing import Any

import pytest

from pydantic.functional_validators import model_validator
from pydantic import BaseModel, ValidationError


def test_wrap_validator_passthrough():
    class M(BaseModel):
        x: int

        @model_validator(mode='wrap')
        @classmethod
        def wrap(cls, data, handler):
            return handler(data)

    assert M(x=1).x == 1


def test_wrap_validator_modifies_input():
    class M(BaseModel):
        x: int

        @model_validator(mode='wrap')
        @classmethod
        def wrap(cls, data, handler):
            if isinstance(data, dict) and 'x' not in data:
                data = {**data, 'x': 42}
            return handler(data)

    assert M().x == 42


def test_wrap_validator_modifies_output():
    class M(BaseModel):
        x: int

        @model_validator(mode='wrap')
        @classmethod
        def wrap(cls, data, handler):
            m = handler(data)
            m.x = m.x * 10
            return m

    assert M(x=2).x == 20


def test_wrap_validator_can_catch_errors():
    class M(BaseModel):
        x: int

        @model_validator(mode='wrap')
        @classmethod
        def wrap(cls, data, handler):
            try:
                return handler(data)
            except ValidationError:
                return handler({'x': 0})

    assert M(x='bad').x == 0


def test_wrap_validator_raise_value_error():
    class M(BaseModel):
        x: int

        @model_validator(mode='wrap')
        @classmethod
        def wrap(cls, data, handler):
            raise ValueError('nope')

    with pytest.raises(ValidationError, match='nope'):
        M(x=1)


def test_before_validator():
    class M(BaseModel):
        a: int
        b: int

        @model_validator(mode='before')
        @classmethod
        def fill(cls, data):
            if isinstance(data, dict):
                data.setdefault('b', data.get('a'))
            return data

    assert M(a=3).b == 3


def test_after_validator_instance_method():
    class M(BaseModel):
        p1: str
        p2: str

        @model_validator(mode='after')
        def check(self):
            if self.p1 != self.p2:
                raise ValueError('passwords do not match')
            return self

    assert M(p1='a', p2='a').p1 == 'a'
    with pytest.raises(ValidationError, match='passwords do not match'):
        M(p1='a', p2='b')


def test_after_validator_runs_after_field_validation():
    seen = []

    class M(BaseModel):
        x: int

        @model_validator(mode='after')
        def check(self):
            seen.append(type(self.x))
            return self

    M(x='5')
    assert seen == [int]


def test_wrap_validator_with_info():
    class M(BaseModel):
        x: int

        @model_validator(mode='wrap')
        @classmethod
        def wrap(cls, data, handler, info):
            assert info.context == {'k': 1}
            return handler(data)

    assert M.model_validate({'x': 1}, context={'k': 1}).x == 1


def test_invalid_mode_raises():
    with pytest.raises(Exception):

        class M(BaseModel):
            x: int

            @model_validator(mode='invalid')
            @classmethod
            def v(cls, data):
                return data

        M(x=1)


def test_mode_is_required():
    with pytest.raises(TypeError):
        model_validator()


def test_mode_keyword_only():
    with pytest.raises(TypeError):
        model_validator('wrap')


def test_decorator_returns_descriptor_proxy():
    def f(cls, data, handler):
        return handler(data)

    proxy = model_validator(mode='wrap')(f)
    assert type(proxy).__name__ == 'PydanticDescriptorProxy'
    assert proxy.decorator_info.mode == 'wrap'


def test_validators_inherited():
    class Base(BaseModel):
        x: int

        @model_validator(mode='wrap')
        @classmethod
        def wrap(cls, data, handler):
            m = handler(data)
            m.x += 1
            return m

    class Child(Base):
        pass

    assert Child(x=1).x == 2
