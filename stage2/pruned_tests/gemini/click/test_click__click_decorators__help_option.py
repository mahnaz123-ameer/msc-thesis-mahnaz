from types import SimpleNamespace
from unittest.mock import MagicMock, patch
import pytest
from click.decorators import help_option


def test_help_option_default_params():
    @help_option()
    def cmd():
        pass

    assert hasattr(cmd, "__click_params__")
    param = cmd.__click_params__[0]
    assert "--help" in param.opts
    assert param.is_flag is True
    assert param.expose_value is False
    assert param.is_eager is True
    assert param.help == "Show this message and exit."


def test_help_option_custom_decls_and_help():
    @help_option("-h", "--help", help="Custom help text")
    def cmd():
        pass

    param = cmd.__click_params__[0]
    assert "-h" in param.opts
    assert "--help" in param.opts
    assert param.help == "Custom help text"


def test_help_option_callback_prints_and_exits():
    @help_option()
    def cmd():
        pass

    param = cmd.__click_params__[0]
    ctx = SimpleNamespace(
        resilient_parsing=False,
        color=None,
        get_help=lambda: "HELP TEXT",
        exit=MagicMock(),
    )
    with patch("click.decorators.echo") as mock_echo:
        param.callback(ctx, param, True)
        mock_echo.assert_called_once_with("HELP TEXT", color=None)
        ctx.exit.assert_called_once()


def test_help_option_callback_noop_when_false_or_resilient():
    @help_option()
    def cmd():
        pass

    param = cmd.__click_params__[0]
    ctx_false = SimpleNamespace(
        resilient_parsing=False, color=None, get_help=MagicMock(), exit=MagicMock()
    )
    ctx_resilient = SimpleNamespace(
        resilient_parsing=True, color=None, get_help=MagicMock(), exit=MagicMock()
    )
    with patch("click.decorators.echo") as mock_echo:
        param.callback(ctx_false, param, False)
        param.callback(ctx_resilient, param, True)
        mock_echo.assert_not_called()
        ctx_false.exit.assert_not_called()
        ctx_resilient.exit.assert_not_called()
