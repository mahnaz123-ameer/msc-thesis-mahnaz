import typing

import pytest

import attr
from attr import Converter

from attr._make import pipe


# ---------- Helpers ----------

def to_int(x: str) -> int:
    return int(x)


def double(x: int) -> int:
    return x * 2


def to_str(x: int) -> str:
    return str(x)


def unannotated(x):
    return x


# ---------- Normal cases: plain callables ----------

def test_single_converter():
    assert pipe(int)("5") == 5


def test_converters_run_in_order():
    assert pipe(to_int, double, to_str)("21") == "42"


def test_order_matters():
    assert pipe(str.strip, int)(" 7 ") == 7
    with pytest.raises(ValueError):
        pipe(int, str.strip)(" x ")


def test_returns_last_value():
    assert pipe(lambda v: v + 1, lambda v: v * 10)(1) == 20


def test_each_converter_called_once_with_previous_result():
    calls = []

    def a(v):
        calls.append(("a", v))
        return v + "a"

    def b(v):
        calls.append(("b", v))
        return v + "b"

    assert pipe(a, b)("") == "ab"
    assert calls == [("a", ""), ("b", "a")]


def test_same_converter_used_multiple_times():
    assert pipe(double, double, double)(1) == 8


def test_plain_pipe_returns_function_not_converter():
    p = pipe(int, str)
    assert callable(p)
    assert not isinstance(p, Converter)


def test_plain_pipe_takes_single_argument():
    p = pipe(int)
    with pytest.raises(TypeError):
        p("1", None, None)


def test_pipe_is_reusable():
    p = pipe(int, double)
    assert p("1") == 2
    assert p("5") == 10


def test_builtin_and_lambda_converters_mix():
    assert pipe(float, round, lambda v: v + 1)("2.6") == 4


def test_nested_pipes():
    inner = pipe(to_int, double)
    assert pipe(inner, to_str)("4") == "8"


def test_none_value_passes_through_identity_converters():
    assert pipe(unannotated, unannotated)(None) is None


def test_exception_in_converter_propagates():
    def boom(v):
        raise RuntimeError("boom")

    with pytest.raises(RuntimeError, match="boom"):
        pipe(int, boom)("1")


def test_later_converters_not_called_after_exception():
    calls = []

    def boom(v):
        raise ValueError

    def record(v):
        calls.append(v)
        return v

    with pytest.raises(ValueError):
        pipe(boom, record)(1)
    assert calls == []


# ---------- Empty pipe ----------

def test_empty_pipe_is_identity():
    p = pipe()
    sentinel = object()
    assert p(sentinel) is sentinel
    assert p(5) == 5


def test_empty_pipe_annotations_use_typevar():
    ann = pipe().__annotations__
    assert isinstance(ann["val"], typing.TypeVar)
    assert ann["val"] is ann["return"]


def test_empty_pipe_is_plain_function():
    assert not isinstance(pipe(), Converter)


# ---------- Annotations ----------

def test_param_type_from_first_converter():
    assert pipe(to_int, double).__annotations__["val"] is str


def test_return_type_from_last_converter():
    assert pipe(to_int, to_str).__annotations__["return"] is str


def test_full_annotations_inferred():
    assert pipe(to_int, double, to_str).__annotations__ == {
        "val": str,
        "return": str,
    }


def test_no_annotations_when_converters_unannotated():
    assert pipe(unannotated, unannotated).__annotations__ == {}


def test_only_param_annotation_when_last_unannotated():
    assert pipe(to_int, unannotated).__annotations__ == {"val": str}


def test_only_return_annotation_when_first_unannotated():
    assert pipe(unannotated, to_str).__annotations__ == {"return": str}


def test_middle_converter_annotations_ignored():
    def middle(x: bytes) -> bytes:
        return x

    assert pipe(unannotated, middle, unannotated).__annotations__ == {}


def test_each_pipe_has_own_annotations():
    a = pipe(to_int)
    b = pipe(to_str)
    assert a.__annotations__ == {"val": str, "return": int}
    assert b.__annotations__ == {"val": int, "return": str}


# ---------- Converter instances ----------

def test_converter_instance_makes_pipe_return_converter():
    p = pipe(int, Converter(lambda v: v + 1))
    assert isinstance(p, Converter)
    assert p.takes_self is True
    assert p.takes_field is True


def test_converter_instance_receives_instance_and_field():
    seen = []

    def conv(val, inst, field):
        seen.append((val, inst, field))
        return val

    p = pipe(int, Converter(conv, takes_self=True, takes_field=True))
    assert p.converter("3", "INST", "FIELD") == 3
    assert seen == [(3, "INST", "FIELD")]


def test_plain_callables_only_get_value_in_converter_pipe():
    seen = []

    def plain(v):
        seen.append(v)
        return v

    p = pipe(plain, Converter(lambda v, s: (v, s), takes_self=True))
    assert p.converter(1, "S", "F") == (1, "S")
    assert seen == [1]


def test_converter_takes_self_only():
    p = pipe(Converter(lambda v, s: f"{v}-{s}", takes_self=True))
    assert p.converter("v", "self", "field") == "v-self"


def test_converter_takes_field_only():
    p = pipe(Converter(lambda v, f: f"{v}-{f}", takes_field=True))
    assert p.converter("v", "self", "field") == "v-field"


def test_converter_without_extra_args():
    p = pipe(Converter(lambda v: v * 3), int)
    assert p.converter("2", None, None) == 222


def test_converter_pipe_callable_with_three_args():
    p = pipe(int, Converter(lambda v: v + 1))
    assert p("1", None, None) == 2


def test_converter_pipe_annotations():
    def first(x: str) -> int:
        return int(x)

    def last(x: int) -> float:
        return float(x)

    p = pipe(first, Converter(last))
    assert p.converter.__annotations__["val"] is str
    assert p.converter.__annotations__["return"] is float


# ---------- Integration with attrs ----------

def test_used_as_attr_converter():
    @attr.s
    class C:
        x = attr.ib(converter=pipe(str.strip, int))

    assert C(" 12 ").x == 12


def test_used_with_default_value():
    @attr.s
    class C:
        x = attr.ib(default="3", converter=pipe(int, double))

    assert C().x == 6


def test_converter_pipe_gets_real_instance_and_field():
    seen = {}

    def conv(val, inst, field):
        seen["inst_type"] = type(inst).__name__
        seen["field"] = field.name
        return val + 1

    @attr.s
    class C:
        x = attr.ib(converter=pipe(int, Converter(conv, takes_self=True, takes_field=True)))

    assert C("1").x == 2
    assert seen == {"inst_type": "C", "field": "x"}


def test_converter_pipe_can_use_earlier_attribute():
    @attr.s
    class C:
        base = attr.ib()
        x = attr.ib(converter=pipe(int, Converter(lambda v, s: v + s.base, takes_self=True)))

    assert C(10, "5").x == 15


def test_pipe_runs_on_setattr_with_convert_hook():
    @attr.s(on_setattr=attr.setters.convert)
    class C:
        x = attr.ib(converter=pipe(str.strip, int))

    c = C("1")
    c.x = " 9 "
    assert c.x == 9


def test_pipe_annotation_used_for_init_signature():
    @attr.s
    class C:
        x = attr.ib(converter=pipe(to_int, double))

    assert C.__init__.__annotations__["x"] is str


def test_pipe_from_attr_converters_is_same_function():
    assert attr.converters.pipe is pipe


# ---------- Invalid inputs ----------

def test_non_callable_converter_fails_on_call():
    p = pipe(int, 5)
    with pytest.raises(TypeError):
        p("1")


def test_none_converter_fails_on_call():
    p = pipe(None)
    with pytest.raises(TypeError):
        p(1)


def test_converter_with_wrong_arity_fails_on_call():
    p = pipe(lambda a, b: a)
    with pytest.raises(TypeError):
        p(1)


def test_converter_error_propagates_with_bad_value():
    with pytest.raises(ValueError):
        pipe(int)("not a number")


def test_plain_pipe_called_without_value_raises():
    with pytest.raises(TypeError):
        pipe(int)()


def test_keyword_arguments_not_accepted():
    with pytest.raises(TypeError):
        pipe(converters=[int])


def test_list_is_not_unpacked():
    p = pipe([int, str])
    with pytest.raises(TypeError):
        p("1")


# ---------- Parametrized table ----------

@pytest.mark.parametrize(
    "converters, value, expected",
    [
        ((), "x", "x"),
        ((int,), "7", 7),
        ((int, double), "7", 14),
        ((int, double, to_str), "7", "14"),
        ((str.upper, str.strip), " ab ", "AB"),
        ((float, int, bool), "0.4", False),
    ],
)
def test_pipe_table(converters, value, expected):
    assert pipe(*converters)(value) == expected
