import pytest

from black.output import color_diff


def test_returns_original_contents_when_color_is_disabled(monkeypatch):
    import black.output

    monkeypatch.setattr(black.output, "_color_enabled", lambda: False)
    contents = "--- original.py\n+++ modified.py\n@@ -1 +1 @@\n-old\n+new"

    assert color_diff(contents) == contents




def test_colors_hunk_headers_cyan_when_color_is_enabled(monkeypatch):
    import black.output

    monkeypatch.setattr(black.output, "_color_enabled", lambda: True)
    contents = "@@ -1,2 +1,2 @@"

    assert color_diff(contents) == "\033[36m@@ -1,2 +1,2 @@\033[0m"




def test_colors_removed_lines_red_when_color_is_enabled(monkeypatch):
    import black.output

    monkeypatch.setattr(black.output, "_color_enabled", lambda: True)
    contents = "-removed line"

    assert color_diff(contents) == "\033[31m-removed line\033[0m"


def test_does_not_color_context_lines(monkeypatch):
    import black.output

    monkeypatch.setattr(black.output, "_color_enabled", lambda: True)
    contents = " unchanged line\n context line"

    assert color_diff(contents) == contents


def test_colors_mixed_diff_lines_correctly(monkeypatch):
    import black.output

    monkeypatch.setattr(black.output, "_color_enabled", lambda: True)
    contents = (
        "--- original.py\n"
        "+++ modified.py\n"
        "@@ -1,2 +1,2 @@\n"
        "-old line\n"
        "+new line\n"
        " unchanged line"
    )

    expected = (
        "\033[1m--- original.py\033[0m\n"
        "\033[1m+++ modified.py\033[0m\n"
        "\033[36m@@ -1,2 +1,2 @@\033[0m\n"
        "\033[31m-old line\033[0m\n"
        "\033[32m+new line\033[0m\n"
        " unchanged line"
    )

    assert color_diff(contents) == expected








def test_empty_string_remains_empty_when_color_is_disabled(monkeypatch):
    import black.output

    monkeypatch.setattr(black.output, "_color_enabled", lambda: False)

    assert color_diff("") == ""




def test_preserves_trailing_newline(monkeypatch):
    import black.output

    monkeypatch.setattr(black.output, "_color_enabled", lambda: True)
    contents = "+added line\n"

    assert color_diff(contents) == "\033[32m+added line\033[0m\n"










def test_does_not_mutate_input_string(monkeypatch):
    import black.output

    monkeypatch.setattr(black.output, "_color_enabled", lambda: True)
    contents = "+added line"
    original = contents

    color_diff(contents)

    assert contents == original


@pytest.mark.parametrize(
    "line, expected",
    [
        ("+++ file", "\033[1m+++ file\033[0m"),
        ("--- file", "\033[1m--- file\033[0m"),
        ("@@ section", "\033[36m@@ section\033[0m"),
        ("+addition", "\033[32m+addition\033[0m"),
        ("-deletion", "\033[31m-deletion\033[0m"),
        
        
    ],
)
def test_colors_each_line_according_to_its_prefix(monkeypatch, line, expected):
    import black.output

    monkeypatch.setattr(black.output, "_color_enabled", lambda: True)

    assert color_diff(line) == expected
