import pytest
from pydantic import ValidationError

from pydantic.validate_call_decorator import validate_call


def test_bare_decorator_validates_arguments():
    @validate_call
    def add(a: int, b: int) -> int:
        return a + b

    assert add(1, 2) == 3


def test_lax_coercion_of_numeric_string():
    @validate_call
    def double(x: int) -> int:
        return x * 2

    assert double("4") == 8


def test_invalid_argument_raises_validation_error():
    @validate_call
    def double(x: int) -> int:
        return x * 2

    with pytest.raises(ValidationError):
        double("not a number")


def test_decorator_with_parentheses():
    @validate_call()
    def greet(name: str) -> str:
        return f"hi {name}"

    assert greet("bob") == "hi bob"


def test_missing_argument_raises_validation_error():
    @validate_call
    def f(a: int) -> int:
        return a

    with pytest.raises(ValidationError):
        f()


def test_keyword_arguments_and_defaults():
    @validate_call
    def f(a: int, b: int = 10) -> int:
        return a + b

    assert f(a=1) == 11
    assert f(1, b="2") == 3


def test_return_not_validated_by_default():
    @validate_call
    def f() -> int:
        return "not an int"

    assert f() == "not an int"


def test_validate_return_true_checks_return_value():
    @validate_call(validate_return=True)
    def f() -> int:
        return "not an int"

    with pytest.raises(ValidationError):
        f()


def test_validate_return_coerces_return_value():
    @validate_call(validate_return=True)
    def f() -> int:
        return "5"

    assert f() == 5


def test_strict_config_disables_coercion():
    @validate_call(config={"strict": True})
    def f(x: int) -> int:
        return x

    assert f(1) == 1
    with pytest.raises(ValidationError):
        f("1")


def test_wrapper_preserves_name_and_doc():
    @validate_call
    def documented(x: int) -> int:
        """Docstring."""
        return x

    assert documented.__name__ == "documented"
    assert documented.__doc__ == "Docstring."


def test_works_on_methods():
    class Calc:
        @validate_call
        def square(self, x: int) -> int:
            return x * x

    assert Calc().square("3") == 9


def test_non_callable_raises_error():
    with pytest.raises(TypeError):
        validate_call(42)
