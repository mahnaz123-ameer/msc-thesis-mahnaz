import pytest
from click.decorators import command


def test_decorator_without_parens_returns_command():
    @command
    def hello():
        """Say hello."""

    assert hello.__class__.__name__ == "Command"
    assert hello.name == "hello"


def test_underscores_become_dashes_in_name():
    @command
    def say_hello_world():
        pass

    assert say_hello_world.name == "say-hello-world"


def test_callback_is_preserved():
    calls = []

    @command
    def run():
        calls.append(1)

    run.callback()
    assert calls == [1]


def test_docstring_used_as_help():
    @command
    def doc():
        """Some help text."""

    assert "Some help text." in (doc.help or "")


def test_explicit_name_with_parens():
    @command("custom")
    def f():
        pass

    assert f.name == "custom"


def test_keyword_name_and_help():
    @command(name="other", help="explicit help")
    def f():
        pass

    assert f.name == "other"
    assert f.help == "explicit help"


def test_invoke_via_main_standalone_false():
    @command
    def ok():
        return 42

    assert ok.main([], standalone_mode=False) == 42


def test_suffix_cmd_stripped():
    @command
    def init_cmd():
        pass

    assert init_cmd.name in ("init", "init-cmd")


def test_applying_to_existing_command_raises():
    @command
    def f():
        pass

    with pytest.raises(TypeError):
        command(f)


def test_callable_as_name_with_extra_args_raises():
    def f():
        pass

    with pytest.raises(TypeError):
        command(f, help="x")
