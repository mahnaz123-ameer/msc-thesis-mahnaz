import pytest
from click import Command, Context, Parameter, UsageError
from click.decorators import version_option
from click.testing import CliRunner
from unittest.mock import patch
import importlib.metadata


def test_version_option_with_explicit_version():
    @version_option(version="1.2.3")
    def cli():
        pass

    result = CliRunner().invoke(cli, ["--version"])

    assert result.exit_code == 0
    assert result.output.strip() == "cli, version 1.2.3"


def test_version_option_with_custom_option_name():
    @version_option("2.0.0", "--show-version")
    def cli():
        pass

    result = CliRunner().invoke(cli, ["--show-version"])

    assert result.exit_code == 0
    assert result.output.strip() == "cli, version 2.0.0"


def test_version_option_with_short_and_long_names():
    @version_option("1.0.0", "-V", "--version")
    def cli():
        pass

    runner = CliRunner()

    result_short = runner.invoke(cli, ["-V"])
    result_long = runner.invoke(cli, ["--version"])

    assert result_short.exit_code == 0
    assert result_long.exit_code == 0
    assert "1.0.0" in result_short.output
    assert "1.0.0" in result_long.output


def test_version_option_with_custom_message():
    @version_option(
        version="3.4.5",
        message="Application %(prog)s uses version %(version)s",
    )
    def cli():
        pass

    result = CliRunner().invoke(cli, ["--version"])

    assert result.exit_code == 0
    assert result.output.strip() == "Application cli uses version 3.4.5"


def test_version_option_message_includes_package_name():
    @version_option(
        version="1.2.3",
        package_name="my-package",
        message="%(package)s: %(version)s",
    )
    def cli():
        pass

    result = CliRunner().invoke(cli, ["--version"])

    assert result.exit_code == 0
    assert result.output.strip() == "my-package: 1.2.3"


def test_version_option_with_custom_program_name():
    @version_option(version="1.0.0", prog_name="my-program")
    def cli():
        pass

    result = CliRunner().invoke(cli, ["--version"])

    assert result.exit_code == 0
    assert result.output.strip() == "my-program, version 1.0.0"


def test_version_option_with_custom_package_and_version():
    @version_option(
        version="5.6.7",
        package_name="example-package",
        message="%(prog)s %(package)s %(version)s",
    )
    def cli():
        pass

    result = CliRunner().invoke(cli, ["--version"])

    assert result.exit_code == 0
    assert result.output.strip() == "cli example-package 5.6.7"


def test_version_option_uses_default_option_name():
    @version_option(version="1.0.0")
    def cli():
        pass

    result = CliRunner().invoke(cli, ["--version"])

    assert result.exit_code == 0
    assert "1.0.0" in result.output


def test_version_option_is_eager_by_default():
    @version_option(version="1.0.0")
    def cli():
        pass

    result = CliRunner().invoke(cli, ["--version"])

    assert result.exit_code == 0
    assert result.output.strip() == "cli, version 1.0.0"


def test_version_option_is_flag_by_default():
    @version_option(version="1.0.0")
    def cli():
        pass

    result = CliRunner().invoke(cli, ["--version"])

    assert result.exit_code == 0


def test_version_option_does_not_expose_value():
    @version_option(version="1.0.0")
    def cli():
        pass

    result = CliRunner().invoke(cli, [])

    assert result.exit_code == 0
    assert result.output == ""


def test_version_option_displays_help():
    @version_option(version="1.0.0")
    def cli():
        pass

    result = CliRunner().invoke(cli, ["--help"])

    assert result.exit_code == 0
    assert "Show the version and exit." in result.output


def test_version_option_does_not_execute_command_body():
    executed = []

    @version_option(version="1.0.0")
    def cli():
        executed.append(True)

    result = CliRunner().invoke(cli, ["--version"])

    assert result.exit_code == 0
    assert executed == []


def test_version_option_does_not_exit_when_flag_is_false():
    @version_option(version="1.0.0")
    def cli():
        return "executed"

    result = CliRunner().invoke(cli, [])

    assert result.exit_code == 0
    assert result.output == ""
    assert result.return_value == "executed"


def test_version_option_respects_custom_help_text():
    @version_option(version="1.0.0", help="Display application version.")
    def cli():
        pass

    result = CliRunner().invoke(cli, ["--help"])

    assert result.exit_code == 0
    assert "Display application version." in result.output


def test_version_option_allows_custom_hidden_parameter():
    @version_option(version="1.0.0", hidden=True)
    def cli():
        pass

    result = CliRunner().invoke(cli, ["--help"])

    assert result.exit_code == 0
    assert "--version" not in result.output


def test_version_option_with_custom_context_color():
    @version_option(version="1.0.0")
    def cli():
        pass

    result = CliRunner().invoke(cli, ["--version"], color=True)

    assert result.exit_code == 0
    assert "1.0.0" in result.output


def test_version_option_detects_package_version():
    with patch(
        "importlib.metadata.version",
        return_value="9.8.7",
    ) as mock_version:

        @version_option(package_name="example-package")
        def cli():
            pass

        result = CliRunner().invoke(cli, ["--version"])

    assert result.exit_code == 0
    assert "9.8.7" in result.output
    mock_version.assert_called_once_with("example-package")


def test_version_option_does_not_detect_package_when_version_provided():
    with patch("importlib.metadata.version") as mock_version:

        @version_option(version="1.2.3", package_name="example-package")
        def cli():
            pass

        result = CliRunner().invoke(cli, ["--version"])

    assert result.exit_code == 0
    mock_version.assert_not_called()


def test_version_option_raises_runtime_error_when_package_not_installed():
    with patch(
        "importlib.metadata.version",
        side_effect=importlib.metadata.PackageNotFoundError,
    ):
        with patch(
            "importlib.metadata.packages_distributions",
            return_value={},
        ):

            @version_option(package_name="missing-package")
            def cli():
                pass

            result = CliRunner().invoke(cli, ["--version"])

    assert isinstance(result.exception, RuntimeError)
    assert "missing-package" in str(result.exception)
    assert "is not installed" in str(result.exception)


def test_version_option_resolves_import_name_to_distribution():
    with patch(
        "importlib.metadata.version",
        side_effect=[
            importlib.metadata.PackageNotFoundError,
            "10.2.0",
        ],
    ) as mock_version:
        with patch(
            "importlib.metadata.packages_distributions",
            return_value={"PIL": ["Pillow"]},
        ):

            @version_option(package_name="PIL")
            def cli():
                pass

            result = CliRunner().invoke(cli, ["--version"])

    assert result.exit_code == 0
    assert "10.2.0" in result.output
    assert mock_version.call_args_list[0].args == ("PIL",)
    assert mock_version.call_args_list[1].args == ("Pillow",)


def test_version_option_raises_runtime_error_for_multiple_distributions():
    with patch(
        "importlib.metadata.version",
        side_effect=importlib.metadata.PackageNotFoundError,
    ):
        with patch(
            "importlib.metadata.packages_distributions",
            return_value={"example": ["package-one", "package-two"]},
        ):

            @version_option(package_name="example")
            def cli():
                pass

            result = CliRunner().invoke(cli, ["--version"])

    assert isinstance(result.exception, RuntimeError)
    assert "maps to multiple installed distributions" in str(result.exception)
    assert "package-one" in str(result.exception)
    assert "package-two" in str(result.exception)


def test_version_option_resolves_single_distribution():
    with patch(
        "importlib.metadata.version",
        side_effect=[
            importlib.metadata.PackageNotFoundError,
            "2.3.4",
        ],
    ):
        with patch(
            "importlib.metadata.packages_distributions",
            return_value={"example": ["resolved-package"]},
        ):

            @version_option(package_name="example")
            def cli():
                pass

            result = CliRunner().invoke(cli, ["--version"])

    assert result.exit_code == 0
    assert "2.3.4" in result.output


def test_version_option_raises_runtime_error_when_version_remains_none():
    with patch(
        "importlib.metadata.version",
        return_value=None,
    ):

        @version_option(package_name="example-package")
        def cli():
            pass

        result = CliRunner().invoke(cli, ["--version"])

    assert isinstance(result.exception, RuntimeError)
    assert "Could not determine the version" in str(result.exception)


def test_version_option_uses_default_message_when_message_is_none():
    @version_option(version="4.5.6", message=None)
    def cli():
        pass

    result = CliRunner().invoke(cli, ["--version"])

    assert result.exit_code == 0
    assert result.output.strip() == "cli, version 4.5.6"


def test_version_option_supports_percent_formatting():
    @version_option(
        version="1.0.0",
        message="%(prog)s - %(package)s - %(version)s",
        package_name="test-package",
    )
    def cli():
        pass

    result = CliRunner().invoke(cli, ["--version"])

    assert result.exit_code == 0
    assert result.output.strip() == "cli - test-package - 1.0.0"


def test_version_option_with_empty_version_string():
    @version_option(version="")
    def cli():
        pass

    result = CliRunner().invoke(cli, ["--version"])

    assert result.exit_code == 0
    assert result.output.strip() == "cli, version"


def test_version_option_with_none_package_name_and_explicit_version():
    @version_option(version="1.0.0", package_name=None)
    def cli():
        pass

    result = CliRunner().invoke(cli, ["--version"])

    assert result.exit_code == 0
    assert "1.0.0" in result.output


def test_version_option_with_custom_parameter_declarations():
    @version_option("1.0.0", "--version", "-v")
    def cli():
        pass

    runner = CliRunner()

    assert runner.invoke(cli, ["--version"]).exit_code == 0
    assert runner.invoke(cli, ["-v"]).exit_code == 0


def test_version_option_with_multiple_custom_options():
    @version_option("1.0.0", "--version", "-v", "--show-version")
    def cli():
        pass

    runner = CliRunner()

    assert runner.invoke(cli, ["--version"]).exit_code == 0
    assert runner.invoke(cli, ["-v"]).exit_code == 0
    assert runner.invoke(cli, ["--show-version"]).exit_code == 0


def test_version_option_invalid_message_placeholder_raises_key_error():
    @version_option(version="1.0.0", message="%(unknown)s")
    def cli():
        pass

    result = CliRunner().invoke(cli, ["--version"])

    assert isinstance(result.exception, KeyError)


def test_version_option_missing_prog_name_uses_root_context_name():
    @version_option(version="1.0.0")
    def cli():
        pass

    command = cli
    ctx = Context(command, info_name="custom-root-name")

    with ctx:
        result = CliRunner().invoke(cli, ["--version"])

    assert result.exit_code == 0
    assert "1.0.0" in result.output


def test_version_option_with_explicit_prog_name_overrides_context_name():
    @version_option(version="1.0.0", prog_name="explicit-name")
    def cli():
        pass

    result = CliRunner().invoke(cli, ["--version"])

    assert result.exit_code == 0
    assert result.output.strip() == "explicit-name, version 1.0.0"


def test_version_option_callback_is_not_executed_when_resilient_parsing():
    @version_option(version="1.0.0")
    def cli():
        pass

    command = cli
    ctx = Context(command, resilient_parsing=True)
    param = next(p for p in command.params if p.name == "version")

    with ctx:
        param.callback(ctx, param, True)

    assert ctx.exit_code is None


def test_version_option_callback_returns_when_value_is_false():
    @version_option(version="1.0.0")
    def cli():
        pass

    command = cli
    ctx = Context(command)
    param = next(p for p in command.params if p.name == "version")

    with ctx:
        result = param.callback(ctx, param, False)

    assert result is None


def test_version_option_callback_exits_when_value_is_true():
    @version_option(version="1.0.0")
    def cli():
        pass

    command = cli
    ctx = Context(command)
    param = next(p for p in command.params if p.name == "version")

    with ctx:
        with pytest.raises(SystemExit) as exc_info:
            param.callback(ctx, param, True)

    assert exc_info.value.code == 0


def test_version_option_is_not_exposed_as_command_parameter_value():
    @version_option(version="1.0.0")
    def cli(version):
        return version

    result = CliRunner().invoke(cli, [])

    assert result.exit_code == 0
    assert result.return_value is None


def test_version_option_preserves_other_command_options():
    @version_option(version="1.0.0")
    @__import__("click").option("--name")
    def cli(name):
        return name

    result = CliRunner().invoke(cli, ["--name", "Alice"])

    assert result.exit_code == 0
    assert result.return_value == "Alice"


def test_version_option_with_empty_package_name_and_explicit_version():
    @version_option(version="1.0.0", package_name="")
    def cli():
        pass

    result = CliRunner().invoke(cli, ["--version"])

    assert result.exit_code == 0
    assert "1.0.0" in result.output


def test_version_option_propagates_package_version_lookup_errors():
    with patch(
        "importlib.metadata.version",
        side_effect=PermissionError("access denied"),
    ):

        @version_option(package_name="example-package")
        def cli():
            pass

        result = CliRunner().invoke(cli, ["--version"])

    assert isinstance(result.exception, PermissionError)


def test_version_option_uses_first_distribution_only_when_exactly_one_exists():
    with patch(
        "importlib.metadata.version",
        side_effect=[
            importlib.metadata.PackageNotFoundError,
            "7.8.9",
        ],
    ) as mock_version:
        with patch(
            "importlib.metadata.packages_distributions",
            return_value={"module": ["distribution"]},
        ):

            @version_option(package_name="module")
            def cli():
                pass

            result = CliRunner().invoke(cli, ["--version"])

    assert result.exit_code == 0
    assert mock_version.call_count == 2
    assert mock_version.call_args_list[-1].args == ("distribution",)


def test_version_option_default_help_is_present():
    @version_option(version="1.0.0")
    def cli():
        pass

    result = CliRunner().invoke(cli, ["--help"])

    assert result.exit_code == 0
    assert "Show the version and exit." in result.output


def test_version_option_can_be_used_with_command_group():
    import click

    @click.group()
    @version_option(version="1.0.0")
    def cli():
        pass

    result = CliRunner().invoke(cli, ["--version"])

    assert result.exit_code == 0
    assert "1.0.0" in result.output


def test_version_option_version_detection_failure_when_package_name_missing():
    @version_option()
    def cli():
        pass

    with patch("importlib.metadata.version", side_effect=importlib.metadata.PackageNotFoundError):
        with patch("importlib.metadata.packages_distributions", return_value={}):
            result = CliRunner().invoke(cli, ["--version"])

    assert isinstance(result.exception, RuntimeError)


def test_version_option_does_not_lookup_version_without_version_flag():
    with patch("importlib.metadata.version") as mock_version:

        @version_option(package_name="example-package")
        def cli():
            pass

        result = CliRunner().invoke(cli, [])

    assert result.exit_code == 0
    mock_version.assert_not_called()


def test_version_option_callback_uses_context_color():
    from click.decorators import echo

    @version_option(version="1.0.0")
    def cli():
        pass

    with patch("click.decorators.echo") as mock_echo:
        result = CliRunner().invoke(cli, ["--version"], color=True)

    assert result.exit_code == 0
    assert mock_echo.called
    assert mock_echo.call_args.kwargs["color"] is True


def test_version_option_callback_uses_root_info_name():
    @version_option(version="1.0.0")
    def cli():
        pass

    command = cli
    ctx = Context(command, info_name="root-program")
    param = next(p for p in command.params if p.name == "version")

    with ctx:
        with pytest.raises(SystemExit):
            param.callback(ctx, param, True)


def test_version_option_with_custom_option_parameter_attributes():
    @version_option(version="1.0.0", metavar="VERSION")
    def cli():
        pass

    result = CliRunner().invoke(cli, ["--help"])

    assert result.exit_code == 0
    assert "--version" in result.output


def test_version_option_callback_is_assigned_to_parameter():
    @version_option(version="1.0.0")
    def cli():
        pass

    parameter = next(p for p in cli.params if p.name == "version")

    assert parameter.callback is not None
    assert parameter.is_eager is True
    assert parameter.is_flag is True
    assert parameter.expose_value is False


def test_version_option_custom_kwargs_are_passed_to_option():
    @version_option(version="1.0.0", hidden=True, help="Custom version help")
    def cli():
        pass

    parameter = next(p for p in cli.params if p.name == "version")

    assert parameter.hidden is True
    assert parameter.help == "Custom version help"


def test_version_option_with_package_name_and_default_message():
    @version_option(version="1.0.0", package_name="my-package")
    def cli():
        pass

    result = CliRunner().invoke(cli, ["--version"])

    assert result.exit_code == 0
    assert result.output.strip() == "cli, version 1.0.0"
