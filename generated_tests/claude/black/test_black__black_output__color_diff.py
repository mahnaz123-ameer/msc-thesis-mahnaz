import pytest

from black.output import color_diff


BOLD = "\033[1m"
CYAN = "\033[36m"
GREEN = "\033[32m"
RED = "\033[31m"
RESET = "\033[0m"


@pytest.fixture(autouse=True)
def colors_enabled(monkeypatch):
    """Make sure NO_COLOR is unset unless a test sets it."""
    monkeypatch.delenv("NO_COLOR", raising=False)


# ---------- Line kinds ----------

def test_added_line_is_green():
    assert color_diff("+added") == GREEN + "+added" + RESET


def test_removed_line_is_red():
    assert color_diff("-removed") == RED + "-removed" + RESET


def test_hunk_header_is_cyan():
    line = "@@ -1,3 +1,4 @@"
    assert color_diff(line) == CYAN + line + RESET


def test_new_file_header_is_bold():
    line = "+++ b/file.py"
    assert color_diff(line) == BOLD + line + RESET


def test_old_file_header_is_bold():
    line = "--- a/file.py"
    assert color_diff(line) == BOLD + line + RESET


def test_context_line_unchanged():
    assert color_diff(" unchanged") == " unchanged"


def test_plain_text_unchanged():
    assert color_diff("no prefix") == "no prefix"


# ---------- Prefix precedence ----------

def test_triple_plus_is_bold_not_green():
    assert color_diff("+++") == BOLD + "+++" + RESET


def test_triple_minus_is_bold_not_red():
    assert color_diff("---") == BOLD + "---" + RESET


def test_four_pluses_still_bold():
    assert color_diff("++++x") == BOLD + "++++x" + RESET


def test_double_plus_is_green():
    assert color_diff("++x") == GREEN + "++x" + RESET


def test_double_minus_is_red():
    assert color_diff("--x") == RED + "--x" + RESET


def test_single_at_sign_unchanged():
    assert color_diff("@ decorator") == "@ decorator"


def test_double_at_without_space_is_cyan():
    assert color_diff("@@x") == CYAN + "@@x" + RESET


def test_lone_plus_is_green():
    assert color_diff("+") == GREEN + "+" + RESET


def test_lone_minus_is_red():
    assert color_diff("-") == RED + "-" + RESET


def test_prefix_must_be_at_line_start():
    assert color_diff(" +x") == " +x"
    assert color_diff(" -x") == " -x"
    assert color_diff(" @@x") == " @@x"
    assert color_diff(" +++x") == " +++x"


# ---------- Full diffs ----------

def test_full_unified_diff():
    diff = "\n".join(
        [
            "--- a/src.py",
            "+++ b/src.py",
            "@@ -1,2 +1,2 @@",
            " import os",
            "-x=1",
            "+x = 1",
        ]
    )
    expected = "\n".join(
        [
            BOLD + "--- a/src.py" + RESET,
            BOLD + "+++ b/src.py" + RESET,
            CYAN + "@@ -1,2 +1,2 @@" + RESET,
            " import os",
            RED + "-x=1" + RESET,
            GREEN + "+x = 1" + RESET,
        ]
    )
    assert color_diff(diff) == expected


def test_trailing_newline_preserved():
    assert color_diff("+a\n") == GREEN + "+a" + RESET + "\n"


def test_line_count_preserved():
    diff = "+a\n-b\n c\n\n@@ x\n"
    assert color_diff(diff).count("\n") == diff.count("\n")


def test_empty_lines_unchanged():
    assert color_diff("\n\n") == "\n\n"


def test_empty_string():
    assert color_diff("") == ""


def test_stripping_codes_gives_original():
    diff = "--- a\n+++ b\n@@ -1 +1 @@\n-old\n+new\n same\n"
    colored = color_diff(diff)
    for code in (BOLD, CYAN, GREEN, RED, RESET):
        colored = colored.replace(code, "")
    assert colored == diff


def test_windows_line_endings_kept_inside_line():
    assert color_diff("+a\r\n-b") == GREEN + "+a\r" + RESET + "\n" + RED + "-b" + RESET


def test_unicode_content():
    assert color_diff("+naïve = 'ü'") == GREEN + "+naïve = 'ü'" + RESET


def test_already_colored_line_not_prefixed():
    line = GREEN + "+x" + RESET
    assert color_diff(line) == line


def test_returns_string():
    assert isinstance(color_diff("+x"), str)


# ---------- NO_COLOR ----------

def test_no_color_returns_input_unchanged(monkeypatch):
    monkeypatch.setenv("NO_COLOR", "1")
    diff = "--- a\n+++ b\n@@ x\n+y\n-z\n"
    assert color_diff(diff) == diff


def test_no_color_empty_value_still_disables(monkeypatch):
    monkeypatch.setenv("NO_COLOR", "")
    assert color_diff("+x") == "+x"


def test_no_color_returns_same_object(monkeypatch):
    monkeypatch.setenv("NO_COLOR", "1")
    diff = "+x"
    assert color_diff(diff) is diff


def test_no_color_with_none_returns_none(monkeypatch):
    monkeypatch.setenv("NO_COLOR", "1")
    assert color_diff(None) is None


def test_other_env_vars_do_not_disable(monkeypatch):
    monkeypatch.setenv("NO_COLOUR", "1")
    monkeypatch.setenv("TERM", "dumb")
    assert color_diff("+x") == GREEN + "+x" + RESET


def test_color_reenabled_after_unset(monkeypatch):
    monkeypatch.setenv("NO_COLOR", "1")
    assert color_diff("+x") == "+x"
    monkeypatch.delenv("NO_COLOR")
    assert color_diff("+x") == GREEN + "+x" + RESET


# ---------- Invalid inputs ----------

def test_none_raises_attribute_error():
    with pytest.raises(AttributeError):
        color_diff(None)


def test_bytes_raise_type_error():
    with pytest.raises(TypeError):
        color_diff(b"+x\n-y")


def test_list_raises_attribute_error():
    with pytest.raises(AttributeError):
        color_diff(["+x"])


def test_missing_argument_raises_type_error():
    with pytest.raises(TypeError):
        color_diff()


# ---------- Parametrized table ----------

@pytest.mark.parametrize(
    "line, expected",
    [
        ("+++ b", BOLD + "+++ b" + RESET),
        ("--- a", BOLD + "--- a" + RESET),
        ("@@ -1 +1 @@", CYAN + "@@ -1 +1 @@" + RESET),
        ("+new", GREEN + "+new" + RESET),
        ("-old", RED + "-old" + RESET),
        (" same", " same"),
        ("", ""),
        ("\\ No newline at end of file", "\\ No newline at end of file"),
    ],
)
def test_line_table(line, expected):
    assert color_diff(line) == expected
