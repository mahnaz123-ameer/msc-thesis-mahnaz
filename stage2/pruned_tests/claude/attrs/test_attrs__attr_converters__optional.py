import typing

import pytest

import attr
from attr import Converter

from attr.converters import optional


# ---------- Helpers ----------

def to_int(x: str) -> int:
    return int(x)


def unannotated(x):
    return x


# ---------- Normal cases ----------

def test_none_returns_none():
    assert optional(int)(None) is None


def test_non_none_is_converted():
    assert optional(int)("5") == 5


@pytest.mark.parametrize("value, expected", [("0", 0), ("-3", -3), (2.9, 2), (True, 1)])
def test_conversion_values(value, expected):
    assert optional(int)(value) == expected


@pytest.mark.parametrize("value", [0, "", False, [], 0.0])
def test_falsy_values_are_converted_not_skipped(value):
    calls = []

    def conv(v):
        calls.append(v)
        return "converted"

    assert optional(conv)(value) == "converted"
    assert calls == [value]


def test_wrapped_converter_not_called_for_none():
    calls = []

    def conv(v):
        calls.append(v)
        return v

    optional(conv)(None)
    assert calls == []


def test_returns_plain_function_for_plain_callable():
    conv = optional(int)
    assert callable(conv)
    assert not isinstance(conv, Converter)


def test_converter_is_reusable():
    conv = optional(str)
    assert [conv(None), conv(1), conv(None), conv(2)] == [None, "1", None, "2"]


def test_converter_returning_none_for_non_none():
    assert optional(lambda v: None)("x") is None


def test_nested_optional():
    conv = optional(optional(int))
    assert conv(None) is None
    assert conv("4") == 4


def test_lambda_converter():
    assert optional(lambda v: v * 2)(3) == 6


def test_class_as_converter():
    assert optional(list)("ab") == ["a", "b"]


def test_composition_with_pipe():
    conv = optional(attr.converters.pipe(str.strip, int))
    assert conv(" 8 ") == 8
    assert conv(None) is None


# ---------- Annotations ----------

def test_annotations_inferred_from_converter():
    conv = optional(to_int)
    assert conv.__annotations__["val"] == typing.Optional[str]
    assert conv.__annotations__["return"] == typing.Optional[int]


def test_annotations_equal_pep604_union():
    conv = optional(to_int)
    assert conv.__annotations__["val"] == (str | None)
    assert conv.__annotations__["return"] == (int | None)


def test_no_annotations_for_unannotated_converter():
    assert optional(unannotated).__annotations__ == {}


def test_only_param_annotation():
    def f(x: bytes):
        return x

    assert optional(f).__annotations__ == {"val": typing.Optional[bytes]}


def test_only_return_annotation():
    def f(x) -> float:
        return float(x)

    assert optional(f).__annotations__ == {"return": typing.Optional[float]}


def test_each_call_has_own_annotations():
    a = optional(to_int)

    def g(x: int) -> str:
        return str(x)

    b = optional(g)
    assert a.__annotations__["val"] == typing.Optional[str]
    assert b.__annotations__["val"] == typing.Optional[int]


def test_builtin_without_signature_has_no_annotations():
    assert optional(int).__annotations__ == {}


# ---------- Converter instances ----------

def test_converter_instance_returns_converter():
    conv = optional(Converter(int))
    assert isinstance(conv, Converter)
    assert conv.takes_self is True
    assert conv.takes_field is True


def test_converter_instance_none_returns_none():
    calls = []
    conv = optional(Converter(lambda v: calls.append(v)))
    assert conv.converter(None, "inst", "field") is None
    assert calls == []


def test_converter_instance_converts_value():
    conv = optional(Converter(int))
    assert conv.converter("3", None, None) == 3


def test_converter_instance_receives_self_and_field():
    seen = []

    def f(val, inst, field):
        seen.append((val, inst, field))
        return val

    conv = optional(Converter(f, takes_self=True, takes_field=True))
    conv.converter(1, "INST", "FIELD")
    assert seen == [(1, "INST", "FIELD")]


def test_converter_instance_takes_self_only():
    conv = optional(Converter(lambda v, s: (v, s), takes_self=True))
    assert conv.converter(1, "S", "F") == (1, "S")


def test_converter_instance_takes_field_only():
    conv = optional(Converter(lambda v, f: (v, f), takes_field=True))
    assert conv.converter(1, "S", "F") == (1, "F")


# ---------- Integration with attrs ----------

def test_attrs_attribute_accepts_none():
    @attr.s
    class C:
        x = attr.ib(converter=optional(int))

    assert C(None).x is None
    assert C("2").x == 2


def test_attrs_default_none():
    @attr.s
    class C:
        x = attr.ib(default=None, converter=optional(int))

    assert C().x is None


def test_define_runs_optional_on_setattr():
    @attr.define
    class C:
        x: typing.Optional[int] = attr.field(default=None, converter=optional(int))

    c = C()
    c.x = "7"
    assert c.x == 7
    c.x = None
    assert c.x is None


def test_init_annotation_from_optional_converter():
    @attr.s
    class C:
        x = attr.ib(converter=optional(to_int))

    assert C.__init__.__annotations__["x"] == typing.Optional[str]


def test_converter_instance_in_attrs_class():
    @attr.s
    class C:
        base = attr.ib()
        x = attr.ib(converter=optional(Converter(lambda v, s: v + s.base, takes_self=True)))

    assert C(10, 5).x == 15
    assert C(10, None).x is None


# ---------- Invalid inputs ----------

def test_conversion_error_propagates():
    with pytest.raises(ValueError):
        optional(int)("abc")


def test_non_callable_converter_fails_on_non_none():
    conv = optional(5)
    assert conv(None) is None
    with pytest.raises(TypeError):
        conv(1)


def test_none_as_converter_fails_on_non_none():
    conv = optional(None)
    assert conv(None) is None
    with pytest.raises(TypeError):
        conv(1)


def test_wrong_arity_converter_fails_on_non_none():
    conv = optional(lambda a, b: a)
    with pytest.raises(TypeError):
        conv(1)


def test_missing_argument_raises():
    with pytest.raises(TypeError):
        optional()


def test_plain_optional_rejects_extra_args():
    with pytest.raises(TypeError):
        optional(int)("1", None, None)


def test_exception_from_converter_propagates():
    def boom(v):
        raise RuntimeError("boom")

    with pytest.raises(RuntimeError, match="boom"):
        optional(boom)(1)
