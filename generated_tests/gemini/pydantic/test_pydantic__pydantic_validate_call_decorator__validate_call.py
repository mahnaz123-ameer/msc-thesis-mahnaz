import pytest
from pydantic import ValidationError
from pydantic.validate_call_decorator import validate_call


def test_validate_call_normal_case():
    @validate_call
    def add(a: int, b: int) -> int:
        return a + b

    assert add(2, 3) == 5


def test_validate_call_coercion():
    @validate_call
    def multiply(a: int, b: int) -> int:
        return a * b

    # Pydantic validates and coerces compatible types
    assert multiply("2", "3") == 6


def test_validate_call_invalid_inputs():
    @validate_call
    def repeat_string(s: str, times: int) -> str:
        return s * times

    with pytest.raises(ValidationError) as exc_info:
        repeat_string("hello", "not-an-int")
    
    errors = exc_info.value.errors()
    assert len(errors) == 1
    assert errors[0]["loc"] == ("times",)


def test_validate_call_with_config():
    # Configuring to forbid extra types or use strict mode, e.g. strict=True
    @validate_call(config={"strict": True})
    def strict_add(a: int, b: int) -> int:
        return a + b

    # Strict mode should prevent string-to-int coercion
    assert strict_add(2, 3) == 5

    with pytest.raises(ValidationError):
        strict_add("2", 3)


def test_validate_call_with_validate_return_enabled():
    @validate_call(validate_return=True)
    def get_number() -> int:
        return "123"  # type: ignore[return-value]

    # Should coerce or validate the return value
    result = get_number()
    assert result == 123


def test_validate_call_with_validate_return_invalid():
    @validate_call(validate_return=True)
    def get_number() -> int:
        return "not-an-int"  # type: ignore[return-value]

    with pytest.raises(ValidationError):
        get_number()


def test_validate_call_missing_arguments():
    @validate_call
    def power(base: int, exp: int = 2) -> int:
        return base ** exp

    assert power(3) == 9

    with pytest.raises(ValidationError):
        power()
