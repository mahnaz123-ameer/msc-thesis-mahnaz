import pytest

from pydantic.functional_validators import field_validator
from pydantic import BaseModel, ValidationError
from pydantic.errors import PydanticUserError


def test_after_validator_transforms_value():
    class M(BaseModel):
        name: str

        @field_validator("name")
        @classmethod
        def upper(cls, v):
            return v.upper()

    assert M(name="abc").name == "ABC"


def test_validator_raising_value_error_gives_validation_error():
    class M(BaseModel):
        x: int

        @field_validator("x")
        @classmethod
        def positive(cls, v):
            if v <= 0:
                raise ValueError("must be positive")
            return v

    assert M(x=1).x == 1
    with pytest.raises(ValidationError) as exc:
        M(x=0)
    assert "must be positive" in str(exc.value)


def test_before_validator_runs_before_type_validation():
    class M(BaseModel):
        x: int

        @field_validator("x", mode="before")
        @classmethod
        def strip(cls, v):
            if isinstance(v, str):
                return v.strip()
            return v

    assert M(x="  5 ").x == 5


def test_after_validator_receives_coerced_value():
    seen = []

    class M(BaseModel):
        x: int

        @field_validator("x", mode="after")
        @classmethod
        def record(cls, v):
            seen.append(type(v))
            return v

    M(x="3")
    assert seen == [int]


def test_wrap_validator():
    class M(BaseModel):
        x: int

        @field_validator("x", mode="wrap")
        @classmethod
        def wrap(cls, v, handler):
            if v == "special":
                return 42
            return handler(v) + 1

    assert M(x="special").x == 42
    assert M(x=1).x == 2


def test_wrap_validator_handler_error_propagates():
    class M(BaseModel):
        x: int

        @field_validator("x", mode="wrap")
        @classmethod
        def wrap(cls, v, handler):
            return handler(v)

    with pytest.raises(ValidationError):
        M(x="abc")


def test_plain_validator_replaces_type_validation():
    class M(BaseModel):
        x: int

        @field_validator("x", mode="plain")
        @classmethod
        def plain(cls, v):
            return v

    assert M(x="not an int").x == "not an int"


def test_multiple_fields():
    class M(BaseModel):
        a: str
        b: str

        @field_validator("a", "b")
        @classmethod
        def strip(cls, v):
            return v.strip()

    m = M(a=" x ", b=" y ")
    assert (m.a, m.b) == ("x", "y")


def test_wildcard_field():
    class M(BaseModel):
        a: int
        b: int

        @field_validator("*")
        @classmethod
        def double(cls, v):
            return v * 2

    m = M(a=1, b=2)
    assert (m.a, m.b) == (2, 4)


def test_validation_info_field_name():
    names = []

    class M(BaseModel):
        a: int
        b: int

        @field_validator("a", "b")
        @classmethod
        def check(cls, v, info):
            names.append(info.field_name)
            return v

    M(a=1, b=2)
    assert names == ["a", "b"]


def test_validation_info_data_has_previous_fields():
    class M(BaseModel):
        password: str
        confirm: str

        @field_validator("confirm")
        @classmethod
        def match(cls, v, info):
            if v != info.data.get("password"):
                raise ValueError("mismatch")
            return v

    assert M(password="a", confirm="a").confirm == "a"
    with pytest.raises(ValidationError):
        M(password="a", confirm="b")


def test_unknown_field_raises_user_error():
    with pytest.raises(PydanticUserError):

        class M(BaseModel):
            a: int

            @field_validator("missing")
            @classmethod
            def check(cls, v):
                return v


def test_unknown_field_with_check_fields_false():
    class M(BaseModel):
        a: int

        @field_validator("missing", check_fields=False)
        @classmethod
        def check(cls, v):
            return v

    assert M(a=1).a == 1


def test_used_without_arguments_raises():
    with pytest.raises(PydanticUserError):

        class M(BaseModel):
            a: int

            @field_validator
            @classmethod
            def check(cls, v):
                return v


def test_non_string_field_raises():
    with pytest.raises(PydanticUserError):
        field_validator(123)


def test_validator_not_run_for_default():
    calls = []

    class M(BaseModel):
        a: int = 0

        @field_validator("a")
        @classmethod
        def check(cls, v):
            calls.append(v)
            return v

    M()
    assert calls == []


def test_validator_on_assignment():
    class M(BaseModel):
        model_config = {"validate_assignment": True}
        a: int

        @field_validator("a")
        @classmethod
        def neg(cls, v):
            return -v

    m = M(a=1)
    m.a = 5
    assert m.a == -5


def test_validator_assertion_error_becomes_validation_error():
    class M(BaseModel):
        a: int

        @field_validator("a")
        @classmethod
        def check(cls, v):
            assert v < 10, "too big"
            return v

    with pytest.raises(ValidationError):
        M(a=100)


def test_without_explicit_classmethod():
    class M(BaseModel):
        a: str

        @field_validator("a")
        def lower(cls, v):
            return v.lower()

    assert M(a="ABC").a == "abc"
