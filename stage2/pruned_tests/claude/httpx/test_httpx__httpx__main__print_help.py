import pytest
from httpx._main import print_help


@pytest.fixture
def help_output(capsys, monkeypatch):
    # Use a wide terminal so table rows are not wrapped unpredictably.
    monkeypatch.setenv("COLUMNS", "200")
    print_help()
    return capsys.readouterr().out


def test_print_help_returns_none(capsys):
    assert print_help() is None
    capsys.readouterr()


def test_print_help_writes_to_stdout(help_output):
    assert help_output.strip() != ""


def test_print_help_writes_nothing_to_stderr(capsys):
    print_help()
    captured = capsys.readouterr()
    assert captured.err == ""


def test_print_help_contains_title(help_output):
    assert "HTTPX" in help_output


def test_print_help_contains_description(help_output):
    assert "A next generation HTTP client." in help_output


def test_print_help_contains_usage_line(help_output):
    assert "Usage:" in help_output
    assert "httpx" in help_output
    assert "<URL> [OPTIONS]" in help_output


def test_print_help_markup_is_not_printed_literally(help_output):
    assert "[bold]" not in help_output
    assert "[/bold]" not in help_output
    assert "[cyan]" not in help_output


def test_print_help_emoji_code_is_rendered(help_output):
    assert ":butterfly:" not in help_output


@pytest.mark.parametrize(
    "option",
    [
        "-m, --method",
        "-p, --params",
        "-c, --content",
        "-d, --data",
        "-f, --files",
        "-j, --json",
        "-h, --headers",
        "--cookies",
        "--auth",
        "--proxy",
        "--timeout",
        "--follow-redirects",
        "--no-verify",
        "--http2",
        "--download",
        "-v, --verbose",
        "--help",
    ],
)
def test_print_help_lists_option(help_output, option):
    assert option in help_output


def test_print_help_contains_option_descriptions(help_output):
    assert "Request method" in help_output
    assert "Disable SSL verification." in help_output
    assert "Automatically follow redirects." in help_output
    assert "Show this message and exit." in help_output


def test_print_help_mentions_defaults(help_output):
    assert "[Default: GET, or POST if a request body is included]" in help_output
    assert "[Default: 5.0]" in help_output


def test_print_help_is_deterministic(capsys, monkeypatch):
    monkeypatch.setenv("COLUMNS", "200")
    print_help()
    first = capsys.readouterr().out
    print_help()
    second = capsys.readouterr().out
    assert first == second


def test_print_help_narrow_terminal_still_works(capsys, monkeypatch):
    monkeypatch.setenv("COLUMNS", "40")
    print_help()
    out = capsys.readouterr().out
    assert "HTTPX" in out
    assert "--help" in out


def test_print_help_rejects_positional_arguments():
    with pytest.raises(TypeError):
        print_help("unexpected")


def test_print_help_rejects_keyword_arguments():
    with pytest.raises(TypeError):
        print_help(verbose=True)
