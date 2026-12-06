import pytest
from pydantic.functional_validators import field_validator
from pydantic import BaseModel, ValidationError


def test_field_validator_before_and_after():
    class M(BaseModel):
        name: str
        age: int

        @field_validator("name", mode="before")
        @classmethod
        def strip_name(cls, v):
            return v.strip() if isinstance(v, str) else v

        @field_validator("age", mode="after")
        @classmethod
        def check_age(cls, v):
            if v < 0:
                raise ValueError("age must be non-negative")
            return v

    m = M(name="  alice  ", age="30")
    assert m.name == "alice"
    assert m.age == 30

    with pytest.raises(ValidationError):
        M(name="bob", age=-1)


def test_field_validator_wrap_mode():
    class M(BaseModel):
        x: int

        @field_validator("x", mode="wrap")
        @classmethod
        def wrap_x(cls, v, handler):
            return handler(v) * 2

    assert M(x=3).x == 6
