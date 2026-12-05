import pytest

from click.core import Command
from click.decorators import command


def test_command_decorates_function_directly():
    def greet() -> None:
        pass

    cmd = command(greet)

    assert isinstance(cmd, Command)
    assert cmd.callback is greet
    assert cmd.name == "greet"


def test_command_decorates_function_with_custom_name():
    def my_handler() -> None:
        pass

    cmd = command(name="custom-cmd")(my_handler)

    assert isinstance(cmd, Command)
    assert cmd.callback is my_handler
    assert cmd.name == "custom-cmd"


def test_command_decorates_lambda_edge_case():
    fn = lambda: None  # noqa: E731
    cmd = command(fn)

    assert isinstance(cmd, Command)
    assert cmd.callback is fn
    assert cmd.name == "<lambda>"


def test_command_with_empty_string_name_edge_case():
    def sample() -> None:
        pass

    cmd = command(name="")(sample)

    assert isinstance(cmd, Command)
    assert cmd.name == ""


def test_command_invalid_callable_raises_type_error():
    with pytest.raises(TypeError):
        command(123)  # type: ignore[arg-type]

    with pytest.raises(TypeError):
        command(None)  # type: ignore[arg-type]


def test_command_invalid_name_type_raises_type_error():
    def sample() -> None:
        pass

    with pytest.raises(TypeError):
        command(name=999)(sample)  # type: ignore[arg-type]
