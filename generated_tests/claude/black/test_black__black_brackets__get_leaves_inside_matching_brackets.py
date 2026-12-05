import pytest

from blib2to3.pgen2 import token
from blib2to3.pytree import Leaf

from black.brackets import get_leaves_inside_matching_brackets


# ---------- Helpers ----------

CHAR_TO_TYPE = {
    "(": token.LPAR,
    ")": token.RPAR,
    "[": token.LSQB,
    "]": token.RSQB,
    "{": token.LBRACE,
    "}": token.RBRACE,
    ",": token.COMMA,
    "=": token.EQUAL,
}


def make_leaves(spec):
    """Build one Leaf per character; letters become NAME leaves."""
    leaves = []
    for ch in spec:
        if ch in CHAR_TO_TYPE:
            leaves.append(Leaf(CHAR_TO_TYPE[ch], ch))
        else:
            leaves.append(Leaf(token.NAME, ch))
    return leaves


def inside(spec):
    """Return the indexes of leaves reported as inside matching brackets."""
    leaves = make_leaves(spec)
    ids = get_leaves_inside_matching_brackets(leaves)
    return {i for i, leaf in enumerate(leaves) if id(leaf) in ids}, ids, leaves


def indexes(spec):
    return inside(spec)[0]


# ---------- Empty / no brackets ----------

def test_empty_sequence_returns_empty_set():
    assert get_leaves_inside_matching_brackets([]) == set()


def test_no_brackets_returns_empty_set():
    assert indexes("abc") == set()


def test_only_closing_brackets_returns_empty_set():
    assert indexes(")]}") == set()


def test_returns_a_set():
    result = get_leaves_inside_matching_brackets(make_leaves("(a)"))
    assert isinstance(result, set)


def test_result_contains_leaf_ids():
    leaves = make_leaves("(a)")
    result = get_leaves_inside_matching_brackets(leaves)
    assert result == {id(leaf) for leaf in leaves}


def test_result_size_matches_selected_leaves():
    idx, ids, _ = inside("x(a,b)y")
    assert len(ids) == len(idx) == 5


# ---------- Simple matching pairs ----------

def test_single_pair_includes_brackets_and_content():
    assert indexes("(a)") == {0, 1, 2}


def test_empty_pair():
    assert indexes("()") == {0, 1}


@pytest.mark.parametrize("spec", ["(a)", "[a]", "{a}"])
def test_all_bracket_kinds(spec):
    assert indexes(spec) == {0, 1, 2}


def test_leaves_outside_pair_are_excluded():
    assert indexes("a(b)c") == {1, 2, 3}


def test_multiple_items_inside():
    assert indexes("f(a,b,c)") == set(range(1, 8))


# ---------- Nesting and siblings ----------

def test_nested_pairs_all_included():
    assert indexes("([a])") == {0, 1, 2, 3, 4}


def test_deeply_nested_mixed_kinds():
    assert indexes("({[a]})") == set(range(7))


def test_sibling_pairs_both_included():
    assert indexes("(a)(b)") == set(range(6))


def test_leaf_between_sibling_pairs_excluded():
    assert indexes("(a)b(c)") == {0, 1, 2, 4, 5, 6}


def test_nested_with_content_at_each_level():
    assert indexes("(a[b]c)") == set(range(7))


def test_sibling_nested_pairs():
    assert indexes("([a],{b})") == set(range(9))


# ---------- Non-matching head ----------

def test_leading_closing_bracket_ignored():
    assert indexes(")(a)") == {1, 2, 3}


def test_leading_leaves_and_closing_brackets_ignored():
    assert indexes("a)]b(c)") == {4, 5, 6}


def test_unmatched_opening_at_head_excluded():
    assert indexes("((a)") == {1, 2, 3}


def test_unmatched_opening_of_other_kind_at_head_excluded():
    assert indexes("[(a)") == {1, 2, 3}


def test_unmatched_opening_head_with_content_excluded():
    # 'x' belongs to the unmatched '[' level and must not be kept.
    assert indexes("[x(a)") == {2, 3, 4}


def test_unmatched_head_content_after_inner_pair_excluded():
    assert indexes("[(a)y") == {1, 2, 3}


# ---------- Non-matching tail ----------

def test_only_opening_bracket_returns_empty_set():
    assert indexes("(a") == set()


def test_trailing_unmatched_opening_excluded():
    assert indexes("(a)(b") == {0, 1, 2}


def test_extra_closing_bracket_stops_processing():
    assert indexes("(a))b(c)") == {0, 1, 2}


def test_closing_after_everything_closed_stops():
    assert indexes("(a)]") == {0, 1, 2}


# ---------- Mismatched kinds ----------

def test_mismatched_closing_kind_returns_empty():
    assert indexes("(a]") == set()


def test_mismatched_closing_stops_further_matches():
    assert indexes("(a)[b)(c)") == {0, 1, 2}


def test_interleaved_brackets_stop_at_mismatch():
    assert indexes("([a)]") == set()


def test_inner_pair_kept_before_outer_mismatch():
    assert indexes("([a]}") == {1, 2, 3}


# ---------- Input types ----------

def test_tuple_input():
    leaves = tuple(make_leaves("(a)"))
    assert get_leaves_inside_matching_brackets(leaves) == {id(l) for l in leaves}


def test_input_not_modified():
    leaves = make_leaves("a(b)c")
    before = [(l.type, l.value) for l in leaves]
    get_leaves_inside_matching_brackets(leaves)
    assert [(l.type, l.value) for l in leaves] == before


def test_multi_character_leaf_values():
    leaves = [
        Leaf(token.NAME, "print"),
        Leaf(token.LPAR, "("),
        Leaf(token.STRING, '"hi"'),
        Leaf(token.COMMA, ","),
        Leaf(token.NUMBER, "42"),
        Leaf(token.RPAR, ")"),
    ]
    result = get_leaves_inside_matching_brackets(leaves)
    assert result == {id(l) for l in leaves[1:]}


def test_invisible_parens_are_brackets():
    leaves = [Leaf(token.LPAR, ""), Leaf(token.NAME, "a"), Leaf(token.RPAR, "")]
    result = get_leaves_inside_matching_brackets(leaves)
    assert result == {id(l) for l in leaves}


# ---------- Large inputs ----------

def test_deep_nesting():
    depth = 2000
    spec = "(" * depth + "a" + ")" * depth
    assert indexes(spec) == set(range(len(spec)))


def test_many_siblings():
    spec = "(a)" * 1000
    assert indexes(spec) == set(range(len(spec)))


def test_deep_nesting_unmatched_outer():
    spec = "(" + "[" * 500 + "a" + "]" * 500
    assert indexes(spec) == set(range(1, len(spec)))


# ---------- Invalid inputs ----------

def test_none_input_raises_type_error():
    with pytest.raises(TypeError):
        get_leaves_inside_matching_brackets(None)


def test_non_leaf_items_raise():
    with pytest.raises((AttributeError, TypeError)):
        get_leaves_inside_matching_brackets([1, 2, 3])


def test_missing_argument_raises_type_error():
    with pytest.raises(TypeError):
        get_leaves_inside_matching_brackets()


# ---------- Parametrized table ----------

@pytest.mark.parametrize(
    "spec, expected",
    [
        ("", set()),
        ("a", set()),
        ("()", {0, 1}),
        ("a()", {1, 2}),
        ("(a,b)", {0, 1, 2, 3, 4}),
        (")(", set()),
        (")()", {1, 2}),
        ("(()", {1, 2}),
        ("())", {0, 1}),
        ("[]{}", {0, 1, 2, 3}),
        ("[)", set()),
        ("x=f(y)", {3, 4, 5}),
    ],
)
def test_table(spec, expected):
    assert indexes(spec) == expected
