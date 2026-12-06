import pytest

from blib2to3.pgen2 import token
from blib2to3.pytree import Leaf

from black.strings import normalize_fstring_quotes


# ---------- Helpers ----------

def leaves(*values):
    return [Leaf(token.FSTRING_MIDDLE, v) for v in values]


def run(quote, values, is_raw=False):
    middles = leaves(*values)
    result_middles, new_quote = normalize_fstring_quotes(quote, middles, is_raw)
    assert result_middles is middles
    return [m.value for m in middles], new_quote


# ---------- Triple double quotes are left alone ----------

def test_triple_double_quote_unchanged():
    assert run('"""', ["it's", 'say "hi"']) == (["it's", 'say "hi"'], '"""')


def test_triple_double_quote_returns_same_list():
    middles = leaves("abc")
    result, quote = normalize_fstring_quotes('"""', middles, False)
    assert result is middles
    assert quote == '"""'


def test_triple_double_quote_raw_unchanged():
    assert run('"""', ["a\\b"], is_raw=True) == (["a\\b"], '"""')


def test_triple_double_quote_with_empty_middles():
    assert normalize_fstring_quotes('"""', [], False) == ([], '"""')


# ---------- Single quotes -> double quotes ----------











def test_unnecessary_escaped_double_quote_removed_even_when_kept():
    # The needless escape is dropped from the leaf even though the quote stays.
    assert run("'", ['a\\"b']) == (['a"b'], "'")


def test_escaped_backslash_before_double_quote_counts_as_unescaped():
    # Two backslashes escape each other, so the double quote is unescaped.
    values, quote = run("'", ['a\\\\"b'])
    assert quote == "'"
    assert values == ['a\\\\"b']












# ---------- Double quotes stay preferred ----------





def test_double_quote_with_escaped_double_quotes_switches_to_single():
    assert run('"', ['say \\"hi\\"']) == (['say "hi"'], "'")


def test_double_quote_equal_escapes_prefers_double():
    # One escaped " vs one ' that would need escaping: keep double quotes.
    assert run('"', ['\\" and \'']) == (['\\" and \''], '"')




# ---------- Triple single quotes ----------





def test_triple_single_quote_ending_with_double_quote_stays():
    # Ending with '"' would need escaping before the closing """.
    assert run("'''", ['say "hi"']) == (['say "hi"'], "'''")


def test_triple_single_quote_ending_with_escaped_double_quote():
    # The trailing quote is already escaped, so nothing needs to change.
    assert run("'''", ['say \\"hi\\"']) == (['say \\"hi\\"'], '"""')




def test_triple_single_quote_edge_case_only_checks_last_middle():
    assert run("'''", ['ends "', "x"]) == (['ends "', "x"], '"""')


# ---------- Multiple middles ----------

def test_counts_are_summed_across_middles():
    # Two escapes removed in one middle, one added in another: net fewer.
    values, quote = run("'", ["\\'a\\'", '"b'])
    assert quote == '"'
    assert values == ["'a'", '\\"b']


def test_more_escapes_across_middles_keeps_quote():
    assert run("'", ["\\'a", '"b"']) == (["\\'a", '"b"'], "'")


def test_all_middles_updated_on_conversion():
    assert run("'", ["\\'x", "\\'y"]) == (["'x", "'y"], '"')


def test_empty_middles_list_single_quote():
    assert normalize_fstring_quotes("'", [], False) == ([], '"')


def test_empty_middles_list_double_quote():
    assert normalize_fstring_quotes('"', [], False) == ([], '"')


# ---------- Raw f-strings ----------



def test_raw_single_quote_with_double_quote_stays():
    assert run("'", ['say "hi"'], is_raw=True) == (['say "hi"'], "'")












def test_raw_any_middle_blocks_conversion():
    assert run("'", ["ok", 'bad "', "ok"], is_raw=True) == (["ok", 'bad "', "ok"], "'")


def test_raw_empty_middles():
    assert normalize_fstring_quotes("'", [], True) == ([], '"')


def test_raw_triple_single_quote_without_triple_double():
    assert run("'''", ['a "b"'], is_raw=True) == (['a "b"'], '"')


def test_raw_triple_single_quote_with_triple_double_stays():
    assert run("'''", ['a """ b'], is_raw=True) == (['a """ b'], "'''")


# ---------- Return value ----------

def test_returns_tuple_of_list_and_str():
    result = normalize_fstring_quotes("'", leaves("x"), False)
    assert isinstance(result, tuple)
    assert isinstance(result[0], list)
    assert isinstance(result[1], str)


def test_leaf_type_is_unchanged():
    middles = leaves("\\'x")
    normalize_fstring_quotes("'", middles, False)
    assert middles[0].type == token.FSTRING_MIDDLE


# ---------- Invalid inputs ----------

def test_triple_single_quote_with_empty_middles_raises():
    with pytest.raises(IndexError):
        normalize_fstring_quotes("'''", [], False)


def test_none_middles_raises_type_error():
    with pytest.raises(TypeError):
        normalize_fstring_quotes("'", None, False)


def test_plain_strings_instead_of_leaves_raise():
    with pytest.raises((AttributeError, TypeError)):
        normalize_fstring_quotes("'", ["abc"], False)


def test_missing_argument_raises_type_error():
    with pytest.raises(TypeError):
        normalize_fstring_quotes("'", leaves("x"))


# ---------- Parametrized table ----------

@pytest.mark.parametrize(
    "quote, values, is_raw, expected_values, expected_quote",
    [
        
        ('"', ["abc"], False, ["abc"], '"'),
        
        ("'", ['a"b'], False, ['a"b'], "'"),
        ('"', ['a\\"b'], False, ['a"b'], "'"),
        ("'''", ["abc"], False, ["abc"], '"""'),
        ('"""', ["abc"], False, ["abc"], '"""'),
        ("'", ["abc"], True, ["abc"], '"'),
        ("'", ['a"b'], True, ['a"b'], "'"),
    ],
)
def test_quote_table(quote, values, is_raw, expected_values, expected_quote):
    assert run(quote, values, is_raw) == (expected_values, expected_quote)
