from types import SimpleNamespace
from unittest.mock import patch
import pytest

from blib2to3.pgen2.tokenize import TokenError, tokenize


def _tok(
    tok_type,
    start_line: int,
    start_col: int,
    end_line: int,
    end_col: int,
    start_index: int,
    end_index: int,
):
    return SimpleNamespace(
        type=tok_type,
        start_line=start_line,
        start_col=start_col,
        end_line=end_line,
        end_col=end_col,
        start_index=start_index,
        end_index=end_index,
    )


def test_tokenize_basic_assignment_and_async_await_tokens():
    src = "async def f():\n    await g()\n"
    tokens = list(tokenize(src))

    assert len(tokens) > 0
    assert tokens[0][1] == "async"
    assert any(t[1] == "await" for t in tokens)


def test_tokenize_ellipsis_splits_into_three_dot_tokens():
    src = "x = ...\n"
    dots = [t for t in tokenize(src) if t[1] == "."]

    assert len(dots) == 3
    assert [t[2][1] for t in dots] == [4, 5, 6]
    assert [t[3][1] for t in dots] == [5, 6, 7]


def test_tokenize_lazy_import_and_non_import_lazy_identifier():
    src_import = "lazy import foo\n"
    tokens_import = list(tokenize(src_import))
    assert tokens_import[0][1] == "lazy"
    assert tokens_import[1][1] == "import"

    src_name = "lazy = 1\n"
    tokens_name = list(tokenize(src_name))
    assert tokens_name[0][1] == "lazy"
    assert tokens_name[0][0] != tokens_import[0][0]


def test_tokenize_empty_string_and_missing_trailing_newline():
    assert list(tokenize("")) == []

    no_nl = list(tokenize("a = 1"))
    assert [t[1] for t in no_nl] == ["a", "=", "1"]


def test_tokenize_unexpected_eof_and_tokenize_error_raise_token_error():
    with pytest.raises(TokenError, match="Unexpected EOF in multi-line statement"):
        list(tokenize("x = (\n"))

    with pytest.raises(TokenError, match="Failed to parse:"):
        list(tokenize("x = 'unterminated"))


def test_tokenize_unknown_token_type_raises_value_error():
    fake_token = _tok("UNKNOWN_TYPE", 1, 0, 1, 1, 0, 1)

    with (
        patch("blib2to3.pgen2.tokenize.pytokens.tokenize", return_value=[fake_token]),
        patch(
            "blib2to3.pgen2.tokenize.transform_whitespace",
            side_effect=lambda tok, *_: tok,
        ),
        pytest.raises(ValueError, match="Unknown token type"),
    ):
        list(tokenize("x"))


def test_tokenize_invalid_source_type_raises_type_error():
    with pytest.raises(TypeError):
        list(tokenize(None))  # type: ignore[arg-type]
