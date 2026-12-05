from types import SimpleNamespace
import pytest

from black.brackets import (
    BRACKET,
    CLOSING_BRACKETS,
    OPENING_BRACKETS,
    get_leaves_inside_matching_brackets,
)


def _leaf(tok_type: int):
    return SimpleNamespace(type=tok_type)


def _pair_for_opening(opening_type: int) -> int:
    for closing_type, matched_opening in BRACKET.items():
        if matched_opening == opening_type and closing_type in CLOSING_BRACKETS:
            return closing_type
    raise AssertionError(f"No closing bracket mapped for opening type {opening_type}")


def test_empty_and_no_opening_brackets():
    assert get_leaves_inside_matching_brackets([]) == set()

    plain_leaves = [_leaf(999), _leaf(1000)]
    assert get_leaves_inside_matching_brackets(plain_leaves) == set()


def test_single_matching_bracket_pair_with_inner_leaves():
    open_type = next(iter(OPENING_BRACKETS))
    close_type = _pair_for_opening(open_type)

    l_open = _leaf(open_type)
    l_mid = _leaf(500)
    l_close = _leaf(close_type)
    l_outside = _leaf(501)

    result = get_leaves_inside_matching_brackets([l_outside, l_open, l_mid, l_close])

    assert result == {id(l_open), id(l_mid), id(l_close)}
    assert id(l_outside) not in result


def test_nested_matching_brackets():
    openings = list(OPENING_BRACKETS)
    outer_open = openings[0]
    outer_close = _pair_for_opening(outer_open)
    inner_open = openings[1] if len(openings) > 1 else outer_open
    inner_close = _pair_for_opening(inner_open)

    o_start = _leaf(outer_open)
    i_start = _leaf(inner_open)
    i_val = _leaf(777)
    i_end = _leaf(inner_close)
    o_end = _leaf(outer_close)

    leaves = [o_start, i_start, i_val, i_end, o_end]
    result = get_leaves_inside_matching_brackets(leaves)

    assert result == {id(leaf) for leaf in leaves}


def test_leading_and_trailing_unmatched_brackets():
    open_type = next(iter(OPENING_BRACKETS))
    close_type = _pair_for_opening(open_type)

    stray_before = _leaf(close_type)
    l_open = _leaf(open_type)
    l_inside = _leaf(888)
    l_close = _leaf(close_type)
    stray_after = _leaf(close_type)

    result = get_leaves_inside_matching_brackets(
        [stray_before, l_open, l_inside, l_close, stray_after]
    )

    assert result == {id(l_open), id(l_inside), id(l_close)}
    assert id(stray_before) not in result
    assert id(stray_after) not in result


def test_unmatched_opening_bracket_drops_enclosed_leaves():
    open_type = next(iter(OPENING_BRACKETS))
    close_type = _pair_for_opening(open_type)

    closed_open = _leaf(open_type)
    closed_item = _leaf(101)
    closed_close = _leaf(close_type)
    unclosed_open = _leaf(open_type)
    unclosed_item = _leaf(102)

    result = get_leaves_inside_matching_brackets(
        [closed_open, closed_item, closed_close, unclosed_open, unclosed_item]
    )

    assert result == {id(closed_open), id(closed_item), id(closed_close)}
    assert id(unclosed_open) not in result
    assert id(unclosed_item) not in result


def test_mismatched_closing_bracket_stops_processing():
    openings = list(OPENING_BRACKETS)
    first_open = openings[0]
    first_close = _pair_for_opening(first_open)

    other_close = next(
        (c for c in CLOSING_BRACKETS if c != first_close),
        first_close,
    )

    l_open = _leaf(first_open)
    l_item = _leaf(202)
    l_mismatch = _leaf(other_close)
    l_later_close = _leaf(first_close)

    if other_close != first_close:
        result = get_leaves_inside_matching_brackets(
            [l_open, l_item, l_mismatch, l_later_close]
        )
        assert result == set()


def test_invalid_inputs_raise_expected_exceptions():
    with pytest.raises(TypeError):
        get_leaves_inside_matching_brackets(None)  # type: ignore[arg-type]

    with pytest.raises(AttributeError):
        get_leaves_inside_matching_brackets([object()])  # type: ignore[list-item]
