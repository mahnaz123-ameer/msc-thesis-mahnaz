import pytest
import token

from black.brackets import get_leaves_inside_matching_brackets
from black.nodes import Leaf


def make_leaf(leaf_type, value):
    return Leaf(leaf_type, value)


def test_returns_empty_set_for_empty_input():
    assert get_leaves_inside_matching_brackets([]) == set()


def test_returns_empty_set_when_no_brackets_exist():
    leaves = [
        make_leaf(token.NAME, "x"),
        make_leaf(token.OP, "+"),
        make_leaf(token.NUMBER, "1"),
    ]

    assert get_leaves_inside_matching_brackets(leaves) == set()


def test_returns_empty_set_for_only_opening_bracket():
    leaves = [make_leaf(token.LPAR, "(")]

    assert get_leaves_inside_matching_brackets(leaves) == set()


def test_returns_empty_set_for_only_closing_bracket():
    leaves = [make_leaf(token.RPAR, ")")]

    assert get_leaves_inside_matching_brackets(leaves) == set()


def test_returns_empty_set_for_unmatched_opening_bracket():
    leaves = [
        make_leaf(token.LPAR, "("),
        make_leaf(token.NAME, "x"),
    ]

    assert get_leaves_inside_matching_brackets(leaves) == set()


def test_includes_matching_parentheses():
    opening = make_leaf(token.LPAR, "(")
    value = make_leaf(token.NAME, "x")
    closing = make_leaf(token.RPAR, ")")

    result = get_leaves_inside_matching_brackets(
        [opening, value, closing]
    )

    assert result == {id(opening), id(value), id(closing)}


def test_includes_matching_square_brackets():
    opening = make_leaf(token.LSQB, "[")
    value = make_leaf(token.NAME, "x")
    closing = make_leaf(token.RSQB, "]")

    result = get_leaves_inside_matching_brackets(
        [opening, value, closing]
    )

    assert result == {id(opening), id(value), id(closing)}


def test_includes_matching_curly_brackets():
    opening = make_leaf(token.LBRACE, "{")
    value = make_leaf(token.NAME, "x")
    closing = make_leaf(token.RBRACE, "}")

    result = get_leaves_inside_matching_brackets(
        [opening, value, closing]
    )

    assert result == {id(opening), id(value), id(closing)}


def test_ignores_unmatched_closing_brackets_at_head():
    leading = make_leaf(token.RPAR, ")")
    opening = make_leaf(token.LPAR, "(")
    value = make_leaf(token.NAME, "x")
    closing = make_leaf(token.RPAR, ")")

    result = get_leaves_inside_matching_brackets(
        [leading, opening, value, closing]
    )

    assert result == {id(opening), id(value), id(closing)}
    assert id(leading) not in result


def test_ignores_unmatched_opening_brackets_at_tail():
    opening = make_leaf(token.LPAR, "(")
    value = make_leaf(token.NAME, "x")
    closing = make_leaf(token.RPAR, ")")
    trailing = make_leaf(token.LSQB, "[")

    result = get_leaves_inside_matching_brackets(
        [opening, value, closing, trailing]
    )

    assert result == {id(opening), id(value), id(closing)}
    assert id(trailing) not in result


def test_includes_nested_matching_parentheses():
    outer_open = make_leaf(token.LPAR, "(")
    first = make_leaf(token.NAME, "a")
    inner_open = make_leaf(token.LPAR, "(")
    second = make_leaf(token.NAME, "b")
    inner_close = make_leaf(token.RPAR, ")")
    third = make_leaf(token.NAME, "c")
    outer_close = make_leaf(token.RPAR, ")")

    leaves = [
        outer_open,
        first,
        inner_open,
        second,
        inner_close,
        third,
        outer_close,
    ]

    result = get_leaves_inside_matching_brackets(leaves)

    assert result == {id(leaf) for leaf in leaves}


def test_includes_nested_different_bracket_types():
    leaves = [
        make_leaf(token.LPAR, "("),
        make_leaf(token.NAME, "a"),
        make_leaf(token.LSQB, "["),
        make_leaf(token.NAME, "b"),
        make_leaf(token.LBRACE, "{"),
        make_leaf(token.NAME, "c"),
        make_leaf(token.RBRACE, "}"),
        make_leaf(token.RSQB, "]"),
        make_leaf(token.RPAR, ")"),
    ]

    result = get_leaves_inside_matching_brackets(leaves)

    assert result == {id(leaf) for leaf in leaves}


def test_preserves_inner_matching_pair_when_outer_is_unmatched():
    outer_open = make_leaf(token.LPAR, "(")
    inner_open = make_leaf(token.LSQB, "[")
    value = make_leaf(token.NAME, "x")
    inner_close = make_leaf(token.RSQB, "]")

    leaves = [outer_open, inner_open, value, inner_close]

    result = get_leaves_inside_matching_brackets(leaves)

    assert result == {id(inner_open), id(value), id(inner_close)}
    assert id(outer_open) not in result


def test_discards_contents_of_unmatched_outer_bracket():
    outer_open = make_leaf(token.LPAR, "(")
    first = make_leaf(token.NAME, "a")
    inner_open = make_leaf(token.LSQB, "[")
    second = make_leaf(token.NAME, "b")
    inner_close = make_leaf(token.RSQB, "]")
    third = make_leaf(token.NAME, "c")

    leaves = [
        outer_open,
        first,
        inner_open,
        second,
        inner_close,
        third,
    ]

    result = get_leaves_inside_matching_brackets(leaves)

    assert result == {id(inner_open), id(second), id(inner_close)}
    assert id(outer_open) not in result
    assert id(first) not in result
    assert id(third) not in result


def test_stops_at_mismatched_closing_bracket():
    opening = make_leaf(token.LPAR, "(")
    value = make_leaf(token.NAME, "x")
    mismatched = make_leaf(token.RSQB, "]")
    later_open = make_leaf(token.LSQB, "[")
    later_value = make_leaf(token.NAME, "y")
    later_close = make_leaf(token.RSQB, "]")

    leaves = [
        opening,
        value,
        mismatched,
        later_open,
        later_value,
        later_close,
    ]

    result = get_leaves_inside_matching_brackets(leaves)

    assert result == set()


def test_stops_at_unmatched_closing_bracket_after_valid_pair():
    opening = make_leaf(token.LPAR, "(")
    value = make_leaf(token.NAME, "x")
    closing = make_leaf(token.RPAR, ")")
    unmatched = make_leaf(token.RSQB, "]")

    result = get_leaves_inside_matching_brackets(
        [opening, value, closing, unmatched]
    )

    assert result == {id(opening), id(value), id(closing)}


def test_handles_multiple_independent_matching_pairs():
    first_open = make_leaf(token.LPAR, "(")
    first_value = make_leaf(token.NAME, "a")
    first_close = make_leaf(token.RPAR, ")")
    second_open = make_leaf(token.LSQB, "[")
    second_value = make_leaf(token.NAME, "b")
    second_close = make_leaf(token.RSQB, "]")

    leaves = [
        first_open,
        first_value,
        first_close,
        second_open,
        second_value,
        second_close,
    ]

    result = get_leaves_inside_matching_brackets(leaves)

    assert result == {id(leaf) for leaf in leaves}


def test_handles_empty_matching_bracket_pairs():
    opening = make_leaf(token.LPAR, "(")
    closing = make_leaf(token.RPAR, ")")

    result = get_leaves_inside_matching_brackets([opening, closing])

    assert result == {id(opening), id(closing)}


def test_handles_adjacent_matching_bracket_pairs():
    leaves = [
        make_leaf(token.LPAR, "("),
        make_leaf(token.RPAR, ")"),
        make_leaf(token.LSQB, "["),
        make_leaf(token.RSQB, "]"),
    ]

    result = get_leaves_inside_matching_brackets(leaves)

    assert result == {id(leaf) for leaf in leaves}


def test_handles_deeply_nested_brackets():
    leaves = []

    for _ in range(20):
        leaves.append(make_leaf(token.LPAR, "("))

    value = make_leaf(token.NAME, "x")
    leaves.append(value)

    for _ in range(20):
        leaves.append(make_leaf(token.RPAR, ")"))

    result = get_leaves_inside_matching_brackets(leaves)

    assert result == {id(leaf) for leaf in leaves}


def test_includes_leaves_at_matching_nesting_levels():
    outer_open = make_leaf(token.LPAR, "(")
    outer_value = make_leaf(token.NAME, "a")
    inner_open = make_leaf(token.LSQB, "[")
    inner_value = make_leaf(token.NAME, "b")
    inner_close = make_leaf(token.RSQB, "]")
    outer_value_2 = make_leaf(token.NAME, "c")
    outer_close = make_leaf(token.RPAR, ")")

    leaves = [
        outer_open,
        outer_value,
        inner_open,
        inner_value,
        inner_close,
        outer_value_2,
        outer_close,
    ]

    result = get_leaves_inside_matching_brackets(leaves)

    assert result == {id(leaf) for leaf in leaves}


def test_returns_leaf_ids_not_leaf_objects():
    opening = make_leaf(token.LPAR, "(")
    value = make_leaf(token.NAME, "x")
    closing = make_leaf(token.RPAR, ")")

    result = get_leaves_inside_matching_brackets(
        [opening, value, closing]
    )

    assert all(isinstance(leaf_id, int) for leaf_id in result)
    assert result == {id(opening), id(value), id(closing)}


def test_does_not_modify_input_list():
    leaves = [
        make_leaf(token.LPAR, "("),
        make_leaf(token.NAME, "x"),
        make_leaf(token.RPAR, ")"),
    ]
    original = leaves.copy()

    get_leaves_inside_matching_brackets(leaves)

    assert leaves == original


def test_handles_repeated_leaf_values():
    first = make_leaf(token.LPAR, "(")
    second = make_leaf(token.NAME, "x")
    third = make_leaf(token.NAME, "x")
    fourth = make_leaf(token.RPAR, ")")

    result = get_leaves_inside_matching_brackets(
        [first, second, third, fourth]
    )

    assert result == {id(first), id(second), id(third), id(fourth)}


def test_handles_unmatched_opening_bracket_followed_by_valid_pair():
    unmatched = make_leaf(token.LPAR, "(")
    opening = make_leaf(token.LSQB, "[")
    value = make_leaf(token.NAME, "x")
    closing = make_leaf(token.RSQB, "]")

    result = get_leaves_inside_matching_brackets(
        [unmatched, opening, value, closing]
    )

    assert result == {id(opening), id(value), id(closing)}


def test_rejects_none_input():
    with pytest.raises(TypeError):
        get_leaves_inside_matching_brackets(None)


def test_rejects_non_iterable_input():
    with pytest.raises(TypeError):
        get_leaves_inside_matching_brackets(42)


def test_rejects_invalid_leaf_object():
    with pytest.raises(AttributeError):
        get_leaves_inside_matching_brackets([object()])


def test_rejects_leaf_with_invalid_type():
    class InvalidLeaf:
        pass

    with pytest.raises(AttributeError):
        get_leaves_inside_matching_brackets([InvalidLeaf()])


def test_handles_generator_input():
    leaves = [
        make_leaf(token.LPAR, "("),
        make_leaf(token.NAME, "x"),
        make_leaf(token.RPAR, ")"),
    ]

    result = get_leaves_inside_matching_brackets(iter(leaves))

    assert result == {id(leaf) for leaf in leaves}
