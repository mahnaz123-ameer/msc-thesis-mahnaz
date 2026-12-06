from unittest.mock import patch
import pytest

from black.output import color_diff


def test_color_diff_disabled_returns_unchanged():
    diff_text = "--- a.py\n+++ b.py\n@@ -1 +1 @@\n-x = 1\n+x = 2\n"
    with patch("black.output._color_enabled", return_value=False):
        assert color_diff(diff_text) == diff_text


def test_color_diff_applies_expected_ansi_codes():
    diff_text = "\n".join(
        [
            "--- src/old.py",
            "+++ src/new.py",
            "@@ -1,2 +1,2 @@",
            " context_line",
            "-removed_line",
            "+added_line",
        ]
    )
    with patch("black.output._color_enabled", return_value=True):
        colored = color_diff(diff_text)

    parts = colored.split("\n")
    assert parts[0] == "\033[1m--- src/old.py\033[0m"
    assert parts[1] == "\033[1m+++ src/new.py\033[0m"
    assert parts[2] == "\033[36m@@ -1,2 +1,2 @@\033[0m"
    assert parts[3] == " context_line"
    assert parts[4] == "\033[31m-removed_line\033[0m"
    assert parts[5] == "\033[32m+added_line\033[0m"


def test_color_diff_empty_and_plain_text():
    with patch("black.output._color_enabled", return_value=True):
        assert color_diff("") == ""
        assert color_diff("plain line\nanother line") == "plain line\nanother line"


def test_color_diff_prefix_precedence():
    diff_text = "--- dash3\n-- dash2\n- dash1\n+++ plus3\n++ plus2\n+ plus1"
    with patch("black.output._color_enabled", return_value=True):
        colored = color_diff(diff_text)

    parts = colored.split("\n")
    assert parts[0] == "\033[1m--- dash3\033[0m"
    assert parts[1] == "\033[31m-- dash2\033[0m"
    assert parts[2] == "\033[31m- dash1\033[0m"
    assert parts[3] == "\033[1m+++ plus3\033[0m"
    assert parts[4] == "\033[32m++ plus2\033[0m"
    assert parts[5] == "\033[32m+ plus1\033[0m"


def test_color_diff_invalid_input_raises_attribute_error():
    with (
        patch("black.output._color_enabled", return_value=True),
        pytest.raises(AttributeError),
    ):
        color_diff(None)  # type: ignore[arg-type]
