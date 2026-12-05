from types import SimpleNamespace
import pytest

from black.strings import normalize_fstring_quotes


def _middle(value: str):
    return SimpleNamespace(value=value)


def test_normalize_fstring_quotes_triple_double_already_preferred():
    middles = [_middle("hello")]
    result_middles, result_quote = normalize_fstring_quotes('"""', middles, False)

    assert result_middles is middles
    assert result_quote == '"""'
    assert middles[0].value == "hello"


def test_normalize_fstring_quotes_single_to_double_without_extra_escapes():
    middles = [_middle("hello world")]
    result_middles, result_quote = normalize_fstring_quotes("'", middles, False)

    assert result_middles is middles
    assert result_quote == '"'
    assert middles[0].value == "hello world"


def test_normalize_fstring_quotes_double_with_unescaped_double_keeps_quote():
    middles = [_middle('say "hi"')]
    result_middles, result_quote = normalize_fstring_quotes('"', middles, False)

    assert result_middles is middles
    assert result_quote == '"'
    assert middles[0].value == 'say "hi"'


def test_normalize_fstring_quotes_triple_single_to_triple_double():
    middles = [_middle("line one\nline two")]
    result_middles, result_quote = normalize_fstring_quotes("'''", middles, False)

    assert result_middles is middles
    assert result_quote == '"""'
    assert middles[0].value == "line one\nline two"


def test_normalize_fstring_quotes_triple_double_ending_with_unescaped_quote():
    middles = [_middle('end"')]
    result_middles, result_quote = normalize_fstring_quotes("'''", middles, False)

    assert result_middles is middles
    assert result_quote == '"""'
    assert middles[0].value == 'end\\"'


def test_normalize_fstring_quotes_raw_fstring_with_and_without_unescaped_new_quote():
    clean_middles = [_middle("raw text")]
    res_middles, res_quote = normalize_fstring_quotes("'", clean_middles, True)
    assert res_middles is clean_middles
    assert res_quote == '"'

    conflict_middles = [_middle('contains " quote')]
    blocked_middles, blocked_quote = normalize_fstring_quotes(
        "'", conflict_middles, True
    )
    assert blocked_middles is conflict_middles
    assert blocked_quote == "'"


def test_normalize_fstring_quotes_empty_middles_edge_case():
    middles = []
    result_middles, result_quote = normalize_fstring_quotes("'", middles, False)

    assert result_middles == []
    assert result_quote == '"'


def test_normalize_fstring_quotes_invalid_inputs_raise_expected_exceptions():
    with pytest.raises(IndexError):
        normalize_fstring_quotes("'''", [], False)

    with pytest.raises(AttributeError):
        normalize_fstring_quotes("'", [object()], False)  # type: ignore[list-item]

    with pytest.raises(AttributeError):
        normalize_fstring_quotes("'", [_middle("a")], True) if False else normalize_fstring_quotes(
            "'", [SimpleNamespace(value=123)], True
        )  # type: ignore[arg-type]
