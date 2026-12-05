import dataclasses
from typing import List, Optional

import pytest

from pydantic.dataclasses import dataclass
from pydantic import ValidationError


def test_basic_dataclass_creation():
    @dataclass
    class Point:
        x: int
        y: int

    p = Point(1, 2)
    assert p.x == 1
    assert p.y == 2


def test_is_stdlib_dataclass():
    @dataclass
    class A:
        a: int

    assert dataclasses.is_dataclass(A)
    assert [f.name for f in dataclasses.fields(A)] == ["a"]


def test_type_coercion_in_lax_mode():
    @dataclass
    class A:
        a: int
        b: float

    obj = A("5", "2.5")
    assert obj.a == 5
    assert obj.b == 2.5


def test_invalid_value_raises_validation_error():
    @dataclass
    class A:
        a: int

    with pytest.raises(ValidationError):
        A("not a number")


def test_missing_argument_raises():
    @dataclass
    class A:
        a: int

    with pytest.raises((ValidationError, TypeError)):
        A()


def test_default_values():
    @dataclass
    class A:
        a: int = 3
        b: Optional[str] = None

    obj = A()
    assert obj.a == 3
    assert obj.b is None


def test_default_factory():
    @dataclass
    class A:
        items: List[int] = dataclasses.field(default_factory=list)

    a1 = A()
    a2 = A()
    a1.items.append(1)
    assert a2.items == []


def test_nested_list_validation():
    @dataclass
    class A:
        items: List[int]

    assert A(["1", 2]).items == [1, 2]
    with pytest.raises(ValidationError):
        A(["x"])


def test_decorator_with_arguments_frozen():
    @dataclass(frozen=True)
    class A:
        a: int

    obj = A(1)
    with pytest.raises(dataclasses.FrozenInstanceError):
        obj.a = 2


def test_eq_and_repr():
    @dataclass
    class A:
        a: int

    assert A(1) == A(1)
    assert A(1) != A(2)
    assert "a=1" in repr(A(1))


def test_order_true():
    @dataclass(order=True)
    class A:
        a: int

    assert A(1) < A(2)


def test_config_strict_mode():
    @dataclass(config={"strict": True})
    class A:
        a: int

    assert A(1).a == 1
    with pytest.raises(ValidationError):
        A("1")


def test_kw_only():
    @dataclass(kw_only=True)
    class A:
        a: int

    assert A(a=1).a == 1
    with pytest.raises(TypeError):
        A(1)


def test_nested_dataclass_from_dict():
    @dataclass
    class Inner:
        x: int

    @dataclass
    class Outer:
        inner: Inner

    o = Outer({"x": "3"})
    assert isinstance(o.inner, Inner)
    assert o.inner.x == 3


def test_post_init_called():
    @dataclass
    class A:
        a: int
        double: int = 0

        def __post_init__(self):
            self.double = self.a * 2

    assert A(4).double == 8


def test_validate_assignment_config():
    @dataclass(config={"validate_assignment": True})
    class A:
        a: int

    obj = A(1)
    obj.a = "5"
    assert obj.a == 5
    with pytest.raises(ValidationError):
        obj.a = "bad"


def test_wrapping_existing_stdlib_dataclass():
    @dataclasses.dataclass
    class Std:
        a: int

    PydStd = dataclass(Std)
    with pytest.raises(ValidationError):
        PydStd("x")
    assert PydStd("3").a == 3


def test_extra_kwargs_rejected():
    @dataclass
    class A:
        a: int

    with pytest.raises((TypeError, ValidationError)):
        A(a=1, b=2)


def test_has_pydantic_attributes():
    @dataclass
    class A:
        a: int

    assert hasattr(A, "__pydantic_validator__")
    assert hasattr(A, "__pydantic_fields__")
