import pytest

from attr._make import Converter
from attr.converters import optional


def test_optional_converts_non_none_and_preserves_none():
    conv = optional(int)

    assert conv(None) is None
    assert conv("42") == 42
    assert conv(0) == 0
    assert conv("") is not None or conv("0") == 0


def test_optional_with_converter_instance_passes_instance_and_field():
    calls = []

    def fn(val, inst, field):
        calls.append((val, inst, field))
        return val.strip().upper()

    wrapped = Converter(fn, takes_self=True, takes_field=True)
    opt_conv = optional(wrapped)

    assert isinstance(opt_conv, Converter)
    assert opt_conv(None, "INST", "FIELD") is None
    assert calls == []

    result = opt_conv("  hello  ", "INST", "FIELD")
    assert result == "HELLO"
    assert calls == [("  hello  ", "INST", "FIELD")]


def test_optional_infers_union_annotations_from_callable():
    def parse_num(raw: str) -> float:
        return float(raw)

    opt_conv = optional(parse_num)

    assert opt_conv.__annotations__.get("val") == (str | None)
    assert opt_conv.__annotations__.get("return") == (float | None)
    assert opt_conv("3.5") == 3.5
    assert opt_conv(None) is None


def test_optional_non_callable_raises_type_error_on_non_none_input():
    opt_conv = optional("not_callable")  # type: ignore[arg-type]

    assert opt_conv(None) is None
    with pytest.raises(TypeError):
        opt_conv("something")


def test_optional_propagates_exception_from_wrapped_converter():
    def strict_positive(x):
        val = int(x)
        if val <= 0:
            raise ValueError("must be positive")
        return val

    opt_conv = optional(strict_positive)

    assert opt_conv(None) is None
    assert opt_conv("5") == 5
    with pytest.raises(ValueError, match="must be positive"):
        opt_conv("-1")
