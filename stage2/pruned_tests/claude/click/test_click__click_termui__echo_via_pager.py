import pytest
import click
from click.testing import CliRunner
from click.termui import echo_via_pager


def _run(*args, **kwargs):
    @click.command()
    def cli():
        echo_via_pager(*args, **kwargs)

    return CliRunner().invoke(cli, [])


def test_plain_string():
    result = _run("hello world")
    assert result.exit_code == 0
    assert result.output == "hello world\n"


def test_empty_string():
    result = _run("")
    assert result.exit_code == 0
    assert result.output == "\n"


def test_multiline_string():
    result = _run("line1\nline2")
    assert result.exit_code == 0
    assert result.output == "line1\nline2\n"


def test_list_of_strings():
    result = _run(["a", "b", "c"])
    assert result.exit_code == 0
    assert result.output == "abc\n"


def test_generator_function():
    def gen():
        yield "foo"
        yield "bar"

    result = _run(gen)
    assert result.exit_code == 0
    assert result.output == "foobar\n"


def test_generator_object():
    result = _run(x for x in ["x", "y"])
    assert result.exit_code == 0
    assert result.output == "xy\n"


def test_non_string_elements_converted():
    result = _run([1, 2, 3])
    assert result.exit_code == 0
    assert result.output == "123\n"


def test_tuple_input():
    result = _run(("a\n", "b\n"))
    assert result.exit_code == 0
    assert result.output == "a\nb\n\n"


def test_empty_list():
    result = _run([])
    assert result.exit_code == 0
    assert result.output == "\n"


def test_color_false_strips_ansi():
    result = _run(click.style("red", fg="red"), color=False)
    assert result.exit_code == 0
    assert "\x1b[" not in result.output
    assert "red" in result.output


def test_non_iterable_raises():
    result = _run(42)
    assert result.exit_code != 0
    assert isinstance(result.exception, TypeError)


def test_none_raises():
    result = _run(None)
    assert result.exit_code != 0
    assert isinstance(result.exception, TypeError)
