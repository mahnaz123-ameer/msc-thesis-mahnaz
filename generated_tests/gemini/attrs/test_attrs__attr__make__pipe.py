from typing import TypeVar
import pytest

from attr._make import Converter, pipe


def test_pipe_composes_callables_in_order():
    conv = pipe(str.strip, str.lower, lambda s: s.replace(" ", "_"))

    assert conv("  Hello World  ") == "hello_world"


def test_pipe_single_converter_and_empty_identity():
    single = pipe(int)
    assert single("42") == 42

    identity = pipe()
    assert identity("unchanged") == "unchanged"
    assert identity(123) == 123
    assert "val" in identity.__annotations__
    assert "return" in identity.__annotations__
    assert isinstance(identity.__annotations__["val"], TypeVar)
    assert identity.__annotations__["return"] is identity.__annotations__["val"]


def test_pipe_with_converter_instance_passes_instance_and_field():
    seen = []

    def ctx_fn(val, inst, field):
        seen.append((val, inst, field))
        return f"{val}:{inst}:{field}"

    ctx_conv = Converter(ctx_fn, takes_self=True, takes_field=True)
    chained = pipe(str.strip, ctx_conv, str.upper)

    assert isinstance(chained, Converter)
    result = chained("  abc  ", "INST_OBJ", "FIELD_OBJ")
    assert result == "ABC:INST_OBJ:FIELD_OBJ"
    assert seen == [("abc", "INST_OBJ", "FIELD_OBJ")]


def test_pipe_infers_annotations_from_first_and_last_converters():
    def parse_int(x: str) -> int:
        return int(x)

    def to_label(n: int) -> str:
        return f"num={n}"

    conv = pipe(parse_int, to_label)
    assert conv.__annotations__.get("val") is str
    assert conv.__annotations__.get("return") is str
    assert conv("7") == "num=7"


def test_pipe_non_callable_raises_type_error_on_call():
    bad_pipe = pipe(str.strip, "not_callable")  # type: ignore[arg-type]

    with pytest.raises(TypeError):
        bad_pipe("hello")


def test_pipe_converter_raising_propagates_exception():
    def boom(val):
        raise ValueError(f"bad value: {val}")

    conv = pipe(str.strip, boom)

    with pytest.raises(ValueError, match="bad value: oops"):
        conv("  oops  ")
