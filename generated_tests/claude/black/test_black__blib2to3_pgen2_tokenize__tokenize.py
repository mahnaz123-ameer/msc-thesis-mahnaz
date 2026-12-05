import pytest

from blib2to3.pgen2 import token
from blib2to3.pgen2.tokenize import TokenError
from blib2to3.pgen2.tokenize import tokenize


def run(source):
    return list(tokenize(source))


def pairs(source):
    ignored = {token.NEWLINE, token.NL, token.ENDMARKER}
    return [(t[0], t[1]) for t in run(source) if t[0] not in ignored]


def types_of(source, text):
    return [t[0] for t in run(source) if t[1] == text]


def test_simple_assignment():
    assert pairs("x = 1\n") == [
        (token.NAME, "x"),
        (token.OP, "="),
        (token.NUMBER, "1"),
    ]


def test_token_positions_and_source_line():
    result = run("x = 1\n")
    assert result[0] == (token.NAME, "x", (1, 0), (1, 1), "x = 1")
    assert result[1] == (token.OP, "=", (1, 2), (1, 3), "x = 1")
    assert result[2] == (token.NUMBER, "1", (1, 4), (1, 5), "x = 1")


def test_multiline_positions():
    result = run("a\nbb\n")
    second = next(t for t in result if t[1] == "bb")
    assert second == (token.NAME, "bb", (2, 0), (2, 2), "bb")


def test_empty_source():
    result = run("")
    assert result[-1][0] == token.ENDMARKER
    assert all(t[1] == "" for t in result)


def test_ends_with_endmarker():
    assert run("x\n")[-1][0] == token.ENDMARKER


def test_no_empty_newline_without_trailing_newline():
    result = run("x = 1")
    assert not any(t[0] == token.NEWLINE and t[1] == "" for t in result)
    assert result[-1][0] == token.ENDMARKER


def test_trailing_newline_yields_newline_token():
    assert types_of("x\n", "\n") == [token.NEWLINE]


def test_whitespace_is_not_yielded():
    assert [value for _, value in pairs("a   +   b\n")] == ["a", "+", "b"]


def test_comment():
    assert (token.COMMENT, "# hello") in pairs("x  # hello\n")


def test_string_literal():
    assert (token.STRING, "'hi'") in pairs("x = 'hi'\n")


def test_multiline_string():
    source = 'x = """a\nb"""\n'
    string = next(t for t in run(source) if t[0] == token.STRING)
    assert string[1] == '"""a\nb"""'
    assert string[2] == (1, 4)
    assert string[3] == (2, 4)
    assert string[4] == 'x = """a'


def test_non_ascii_identifier():
    assert pairs("café\n") == [(token.NAME, "café")]


def test_indent_and_dedent():
    types = [t[0] for t in run("if x:\n    y\nz\n")]
    assert types.count(token.INDENT) == 1
    assert types.count(token.DEDENT) == 1
    assert types.index(token.INDENT) < types.index(token.DEDENT)


def test_newline_inside_brackets_is_not_statement_end():
    types = [t[0] for t in run("(a,\n b)\n")]
    assert types.count(token.NEWLINE) == 1
    assert token.NL in types


@pytest.mark.parametrize(
    "keyword, expected",
    [("async", token.ASYNC), ("await", token.AWAIT)],
)
def test_async_and_await_token_types(keyword, expected):
    result = run(f"{keyword} x\n")
    assert result[0] == (
        expected,
        keyword,
        (1, 0),
        (1, len(keyword)),
        f"{keyword} x",
    )


def test_async_prefix_is_ordinary_name():
    assert pairs("asyncio\n") == [(token.NAME, "asyncio")]


def test_ellipsis_is_split_into_three_dots():
    dots = [t for t in run("x = ...\n") if t[1] == "."]
    assert dots == [
        (token.OP, ".", (1, 4), (1, 5), "x = ..."),
        (token.OP, ".", (1, 5), (1, 6), "x = ..."),
        (token.OP, ".", (1, 6), (1, 7), "x = ..."),
    ]


@pytest.mark.parametrize(
    "source",
    [
        "lazy import os\n",
        "lazy from os import path\n",
        "x; lazy import os\n",
        "if x: lazy import os\n",
        "if x:\n    lazy import os\n",
        "x\nlazy import os\n",
        "# comment\nlazy import os\n",
        "\nlazy import os\n",
    ],
)
def test_lazy_is_keyword_before_import_at_statement_start(source):
    assert types_of(source, "lazy") == [token.LAZY]


@pytest.mark.parametrize(
    "source",
    [
        "lazy",
        "lazy\n",
        "lazy = 1\n",
        "lazy()\n",
        "lazy.attr\n",
        "x = lazy\n",
        "import lazy\n",
        "from lazy import x\n",
        "x lazy import os\n",
        "lazy\nimport os\n",
    ],
)
def test_lazy_is_name_in_other_contexts(source):
    assert types_of(source, "lazy") == [token.NAME]


def test_repeated_lazy_only_first_is_considered():
    assert types_of("lazy lazy import os\n", "lazy") == [token.NAME, token.NAME]


def test_stashed_lazy_keeps_order_and_position():
    result = run("lazy = 1\n")
    assert result[0] == (token.NAME, "lazy", (1, 0), (1, 4), "lazy = 1")
    assert result[1][1] == "="


def test_explicit_none_grammar():
    assert list(tokenize("x\n", grammar=None)) == run("x\n")


def test_returns_lazy_iterator():
    result = tokenize("x\n")
    assert iter(result) is result
    assert next(result)[1] == "x"


def test_unterminated_triple_quoted_string():
    with pytest.raises(TokenError) as exc_info:
        run('x = """abc\n')
    message, position = exc_info.value.args
    assert message == "Unexpected EOF in multi-line statement"
    assert len(position) == 2


def test_unclosed_bracket():
    with pytest.raises(TokenError):
        run("x = (1,\n")


def test_unterminated_single_quoted_string():
    with pytest.raises(TokenError):
        run("x = 'abc\n")


def test_inconsistent_dedent():
    with pytest.raises(TokenError) as exc_info:
        run("if x:\n    a\n  b\n")
    assert exc_info.value.args[0].startswith("Failed to parse: ")


@pytest.mark.parametrize("source", [None, 123, ["x"]])
def test_non_string_without_split_raises_attribute_error(source):
    with pytest.raises(AttributeError):
        run(source)


def test_bytes_input_raises_type_error():
    with pytest.raises(TypeError):
        run(b"x = 1\n")
