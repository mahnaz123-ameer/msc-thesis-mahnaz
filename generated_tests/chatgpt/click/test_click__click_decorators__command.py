import pytest
import click

from click.decorators import command


def test_command_decorates_function():
    @command
    def hello():
        """Say hello."""
        click.echo("Hello")

    assert isinstance(hello, click.Command)


def test_command_uses_function_name_as_command_name():
    @command
    def hello_world():
        pass

    assert hello_world.name == "hello-world"


def test_command_preserves_function_docstring():
    @command
    def hello():
        """This is a test command."""

    assert hello.help == "This is a test command."


def test_command_without_docstring():
    @command
    def hello():
        pass

    assert hello.help is None


def test_command_with_arguments():
    @command
    def greet(name):
        click.echo(f"Hello {name}")

    assert isinstance(greet, click.Command)
    assert len(greet.params) == 1
    assert greet.params[0].name == "name"


def test_command_with_options():
    @command
    @click.option("--count", default=1, type=int)
    def repeat(count):
        pass

    assert len(repeat.params) == 1
    assert repeat.params[0].name == "count"


def test_command_with_arguments_and_options():
    @command
    @click.option("--uppercase", is_flag=True)
    @click.argument("name")
    def greet(name, uppercase):
        pass

    assert len(greet.params) == 2
    assert {param.name for param in greet.params} == {
        "name",
        "uppercase",
    }


def test_command_with_custom_name():
    @command(name="custom-command")
    def hello():
        pass

    assert hello.name == "custom-command"


def test_command_with_explicit_help():
    @command(help="Custom command description.")
    def hello():
        """Original docstring."""

    assert hello.help == "Custom command description."


def test_command_with_epilog():
    @command(epilog="Additional information.")
    def hello():
        pass

    assert hello.epilog == "Additional information."


def test_command_with_hidden_option():
    @command(hidden=True)
    def hello():
        pass

    assert hello.hidden is True


def test_command_with_deprecated_flag():
    @command(deprecated=True)
    def hello():
        pass

    assert hello.deprecated is True


def test_command_with_no_args():
    @command()
    def hello():
        pass

    assert isinstance(hello, click.Command)
    assert hello.params == []


def test_command_returns_click_command_instance():
    def hello():
        pass

    result = command(hello)

    assert isinstance(result, click.Command)


def test_command_preserves_original_callback():
    def hello():
        return "result"

    result = command(hello)

    assert result.callback is hello
    assert result.callback() == "result"


def test_command_with_empty_function_name():
    def hello():
        pass

    result = command(hello)

    assert result.name == "hello"


def test_command_with_unicode_function_name():
    def café():
        pass

    result = command(café)

    assert result.name == "café"


def test_command_with_function_annotations():
    @command
    def add(a: int, b: int):
        return a + b

    assert isinstance(add, click.Command)
    assert len(add.params) == 2


def test_command_with_default_argument():
    @command
    def greet(name="World"):
        pass

    assert len(greet.params) == 1
    assert greet.params[0].name == "name"
    assert greet.params[0].default == "World"


def test_command_with_multiple_decorators():
    @command
    @click.option("--verbose", is_flag=True)
    @click.option("--count", default=1, type=int)
    def hello(verbose, count):
        pass

    assert isinstance(hello, click.Command)
    assert len(hello.params) == 2


def test_command_with_context_settings():
    settings = {"help_option_names": ["-h", "--help"]}

    @command(context_settings=settings)
    def hello():
        pass

    assert hello.context_settings == settings


def test_command_with_short_help():
    @command(short_help="Short description.")
    def hello():
        """Long description."""

    assert hello.short_help == "Short description."


def test_command_with_custom_options():
    @command(
        name="greet",
        help="Greet someone.",
        short_help="Greeting command.",
    )
    def hello():
        pass

    assert hello.name == "greet"
    assert hello.help == "Greet someone."
    assert hello.short_help == "Greeting command."


def test_command_rejects_non_callable_integer():
    with pytest.raises(TypeError):
        command(123)


def test_command_rejects_non_callable_string():
    with pytest.raises(TypeError):
        command("hello")


def test_command_rejects_non_callable_none():
    with pytest.raises(TypeError):
        command(None)


def test_command_rejects_non_callable_list():
    with pytest.raises(TypeError):
        command([])


def test_command_rejects_non_callable_object():
    with pytest.raises(TypeError):
        command(object())


def test_command_with_callable_object():
    class CallableObject:
        def __call__(self):
            pass

    result = command(CallableObject())

    assert isinstance(result, click.Command)


def test_command_with_lambda():
    result = command(lambda: None)

    assert isinstance(result, click.Command)
    assert result.name == "<lambda>"


def test_command_is_invokable_with_click_runner():
    @command
    def hello():
        click.echo("Hello, World!")

    runner = click.testing.CliRunner()
    result = runner.invoke(hello)

    assert result.exit_code == 0
    assert result.output == "Hello, World!\n"


def test_command_help_option():
    @command
    def hello():
        """A simple greeting command."""

    runner = click.testing.CliRunner()
    result = runner.invoke(hello, ["--help"])

    assert result.exit_code == 0
    assert "A simple greeting command." in result.output
    assert "Usage:" in result.output


def test_command_with_required_argument():
    @command
    @click.argument("name")
    def greet(name):
        click.echo(f"Hello {name}")

    runner = click.testing.CliRunner()

    result = runner.invoke(greet, ["Alice"])

    assert result.exit_code == 0
    assert "Hello Alice" in result.output


def test_command_missing_required_argument():
    @command
    @click.argument("name")
    def greet(name):
        pass

    runner = click.testing.CliRunner()
    result = runner.invoke(greet)

    assert result.exit_code != 0
    assert "Missing argument" in result.output


def test_command_with_environment_variable_option():
    @command
    @click.option("--name", envvar="USER_NAME")
    def greet(name):
        click.echo(name)

    runner = click.testing.CliRunner()
    result = runner.invoke(greet, env={"USER_NAME": "Alice"})

    assert result.exit_code == 0
    assert "Alice" in result.output
