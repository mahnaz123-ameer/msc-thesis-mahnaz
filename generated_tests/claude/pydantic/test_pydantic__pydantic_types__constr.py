import re
import typing

import pytest
from pydantic import TypeAdapter, ValidationError

from pydantic.types import constr


def test_returns_annotated_str():
    tp = constr()
    assert typing.get_origin(tp) is typing.Annotated
    assert typing.get_args(tp)[0] is str


def test_metadata_holds_constraints():
    tp = constr(min_length=2, max_length=5, to_upper=True)
    constraints = typing.get_args(tp)[1]
    assert type(constraints).__name__ == "StringConstraints"
    assert constraints.min_length == 2
    assert constraints.max_length == 5
    assert constraints.to_upper is True
    assert constraints.to_lower is None


def test_no_constraints_accepts_any_string():
    assert TypeAdapter(constr()).validate_python("anything") == "anything"


def test_strip_whitespace_and_upper():
    ta = TypeAdapter(constr(strip_whitespace=True, to_upper=True))
    assert ta.validate_python("  hello  ") == "HELLO"


def test_to_lower():
    assert TypeAdapter(constr(to_lower=True)).validate_python("HeLLo") == "hello"


def test_min_length_boundary():
    ta = TypeAdapter(constr(min_length=3))
    assert ta.validate_python("abc") == "abc"
    with pytest.raises(ValidationError):
        ta.validate_python("ab")


def test_max_length_boundary():
    ta = TypeAdapter(constr(max_length=3))
    assert ta.validate_python("abc") == "abc"
    with pytest.raises(ValidationError):
        ta.validate_python("abcd")


def test_empty_string_with_min_length_zero():
    assert TypeAdapter(constr(min_length=0)).validate_python("") == ""


def test_pattern_string():
    ta = TypeAdapter(constr(pattern=r"^[a-z]+$"))
    assert ta.validate_python("abc") == "abc"
    with pytest.raises(ValidationError):
        ta.validate_python("ABC")


def test_pattern_compiled():
    ta = TypeAdapter(constr(pattern=re.compile(r"^\d{3}$")))
    assert ta.validate_python("123") == "123"
    with pytest.raises(ValidationError):
        ta.validate_python("12a")


def test_strict_rejects_non_string():
    with pytest.raises(ValidationError):
        TypeAdapter(constr(strict=True)).validate_python(123)


def test_non_string_rejected_in_lax_mode():
    with pytest.raises(ValidationError):
        TypeAdapter(constr()).validate_python(123)


def test_positional_argument_raises_type_error():
    with pytest.raises(TypeError):
        constr(True)
