import pytest
import click
from click.decorators import password_option


def test_password_option_defaults():
    """Test that password_option sets the correct default arguments."""
    @password_option()
    def dummy():
        pass

    # Find the option parameter attached to the command
    option_param = None
    for param in dummy.__click_params__:
        if "--password" in param.opts:
            option_param = param
            break

    assert option_param is not None
    assert option_param.prompt is True
    assert option_param.confirmation_prompt is True
    assert option_param.hide_input is True


def test_password_option_custom_decls():
    """Test password_option with custom parameter declarations."""
    @password_option("--pass", "-p")
    def dummy():
        pass

    option_param = None
    for param in dummy.__click_params__:
        if "--pass" in param.opts and "-p" in param.secondary_opts:
            option_param = param
            break

    assert option_param is not None
    assert option_param.prompt is True
    assert option_param.confirmation_prompt is True
    assert option_param.hide_input is True


def test_password_option_override_kwargs():
    """Test that default kwargs can be overridden by user-supplied kwargs."""
    @password_option(
        "--secret",
        prompt="Enter secret:",
        confirmation_prompt=False,
        hide_input=False
    )
    def dummy():
        pass

    option_param = None
    for param in dummy.__click_params__:
        if "--secret" in param.opts:
            option_param = param
            break

    assert option_param is not None
    assert option_param.prompt == "Enter secret:"
    assert option_param.confirmation_prompt is False
    assert option_param.hide_input is False


def test_password_option_execution():
    """Test that the decorated function integrates correctly with Click context."""
    @click.command()
    @password_option()
    def cli(password):
        click.echo(f"Received: {password}")

    runner = click.testing.CliRunner()
    # Provide matching inputs for prompt and confirmation prompt
    result = runner.invoke(cli, input="secret123\nsecret123\n")
    
    assert result.exit_code == 0
    assert "Received: secret123" in result.output


def test_password_option_mismatched_confirmation():
    """Test that Click fails if the confirmation password does not match."""
    @click.command()
    @password_option()
    def cli(password):
        click.echo(f"Received: {password}")

    runner = click.testing.CliRunner()
    # Provide mismatched inputs for prompt and confirmation prompt
    result = runner.invoke(cli, input="secret123\ndifferent123\n")
    
    assert result.exit_code != 0
    assert "Error: The two entered values do not match." in result.output
