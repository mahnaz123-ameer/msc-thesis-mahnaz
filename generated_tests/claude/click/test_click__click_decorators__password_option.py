import pytest

import click
from click.testing import CliRunner
from click.decorators import password_option


def _param_of(f):
    return f.__click_params__[0]


def test_default_declaration_is_password():
    @password_option()
    def f(password):
        pass

    param = _param_of(f)
    assert isinstance(param, click.Option)
    assert param.opts == ["--password"]
    assert param.name == "password"


def test_defaults_prompt_confirmation_and_hidden():
    @password_option()
    def f(password):
        pass

    param = _param_of(f)
    assert param.prompt
    assert param.confirmation_prompt
    assert param.hide_input is True


def test_custom_declarations():
    @password_option("--pw", "-p")
    def f(pw):
        pass

    param = _param_of(f)
    assert "--pw" in param.opts
    assert "-p" in param.opts
    assert param.name == "pw"


def test_kwargs_override_defaults():
    @password_option(hide_input=False, confirmation_prompt=False, prompt="Secret")
    def f(password):
        pass

    param = _param_of(f)
    assert param.hide_input is False
    assert not param.confirmation_prompt
    assert param.prompt == "Secret"


def test_prompts_and_confirms_password():
    @click.command()
    @password_option()
    def cli(password):
        click.echo(f"got:{password}")

    result = CliRunner().invoke(cli, [], input="secret\nsecret\n")
    assert result.exit_code == 0
    assert "got:secret" in result.output


def test_input_is_hidden_in_output():
    @click.command()
    @password_option()
    def cli(password):
        click.echo("done")

    result = CliRunner().invoke(cli, [], input="hunter2\nhunter2\n")
    assert result.exit_code == 0
    assert "hunter2" not in result.output
    assert "Password" in result.output


def test_password_given_on_command_line_skips_prompt():
    @click.command()
    @password_option()
    def cli(password):
        click.echo(f"got:{password}")

    result = CliRunner().invoke(cli, ["--password", "abc"])
    assert result.exit_code == 0
    assert result.output == "got:abc\n"


def test_mismatched_confirmation_reprompts():
    @click.command()
    @password_option()
    def cli(password):
        click.echo(f"got:{password}")

    result = CliRunner().invoke(cli, [], input="one\ntwo\nthree\nthree\n")
    assert result.exit_code == 0
    assert "got:three" in result.output


def test_mismatched_confirmation_then_eof_aborts():
    @click.command()
    @password_option()
    def cli(password):
        click.echo(f"got:{password}")

    result = CliRunner().invoke(cli, [], input="one\ntwo\n")
    assert result.exit_code != 0
    assert "got:" not in result.output


def test_no_prompt_when_disabled():
    @click.command()
    @password_option(prompt=False)
    def cli(password):
        click.echo(repr(password))

    result = CliRunner().invoke(cli, [])
    assert result.exit_code == 0
    assert result.output == "None\n"


def test_returns_function_unchanged():
    def f(password):
        pass

    assert password_option()(f) is f


def test_unknown_kwarg_raises_type_error():
    def f(password):
        pass

    with pytest.raises(TypeError):
        password_option(not_a_real_kwarg=True)(f)


def test_invalid_declaration_raises_type_error():
    def f(password):
        pass

    with pytest.raises(TypeError):
        password_option("password")(f)
