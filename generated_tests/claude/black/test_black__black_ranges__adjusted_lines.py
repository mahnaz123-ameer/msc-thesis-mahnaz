import pytest

from black.ranges import adjusted_lines


def src(*lines):
    """Join lines into a newline-terminated source string."""
    return "".join(line + "\n" for line in lines)


ORIGINAL = src("a", "b", "c", "d", "e")


# ---------- Unchanged source ----------

def test_identical_sources_keep_single_range():
    assert adjusted_lines([(2, 3)], ORIGINAL, ORIGINAL) == [(2, 3)]


def test_identical_sources_keep_multiple_ranges():
    assert adjusted_lines([(1, 1), (4, 5)], ORIGINAL, ORIGINAL) == [(1, 1), (4, 5)]


def test_whole_file_range():
    assert adjusted_lines([(1, 5)], ORIGINAL, ORIGINAL) == [(1, 5)]


def test_single_line_range():
    assert adjusted_lines([(3, 3)], ORIGINAL, ORIGINAL) == [(3, 3)]


def test_empty_lines_collection():
    assert adjusted_lines([], ORIGINAL, src("x")) == []


def test_returns_list_of_tuples():
    result = adjusted_lines([(1, 2)], ORIGINAL, ORIGINAL)
    assert isinstance(result, list)
    assert all(isinstance(r, tuple) for r in result)


# ---------- Shifts from edits outside the range ----------

def test_lines_inserted_before_range_shift_it_down():
    modified = src("new1", "new2", "a", "b", "c", "d", "e")
    assert adjusted_lines([(3, 4)], ORIGINAL, modified) == [(5, 6)]


def test_lines_deleted_before_range_shift_it_up():
    modified = src("c", "d", "e")
    assert adjusted_lines([(4, 5)], ORIGINAL, modified) == [(2, 3)]


def test_lines_inserted_after_range_do_not_shift_it():
    modified = src("a", "b", "c", "d", "e", "f", "g")
    assert adjusted_lines([(1, 2)], ORIGINAL, modified) == [(1, 2)]


def test_lines_deleted_after_range_do_not_shift_it():
    modified = src("a", "b")
    assert adjusted_lines([(1, 2)], ORIGINAL, modified) == [(1, 2)]


def test_insertion_between_two_ranges_shifts_only_second():
    modified = src("a", "b", "x", "y", "c", "d", "e")
    assert adjusted_lines([(1, 1), (4, 5)], ORIGINAL, modified) == [(1, 1), (6, 7)]


# ---------- Ranges overlapping changed blocks ----------

def test_range_inside_changed_block_expands_to_block():
    modified = src("a", "B1", "B2", "B3", "d", "e")
    # line 2..3 ("b", "c") was replaced by three lines.
    assert adjusted_lines([(2, 3)], ORIGINAL, modified) == [(2, 4)]


def test_range_touching_start_of_changed_block_expands():
    modified = src("a", "b", "X", "Y", "e")
    # "c", "d" (3..4) became "X", "Y"; asking for 3..3 expands to the block.
    assert adjusted_lines([(3, 3)], ORIGINAL, modified) == [(3, 4)]


def test_docstring_example_function_signature():
    original = src(
        "def my_func(arg1, arg2,",
        "            arg3,):",
        "  pass",
    )
    modified = src(
        "def my_func(",
        "    arg1,",
        "    arg2,",
        "    arg3,",
        "):",
        "  pass",
    )
    assert adjusted_lines([(2, 2)], original, modified) == [(1, 5)]


def test_unchanged_line_after_reformatted_block_is_shifted():
    original = src(
        "def my_func(arg1, arg2,",
        "            arg3,):",
        "  pass",
    )
    modified = src(
        "def my_func(",
        "    arg1,",
        "    arg2,",
        "    arg3,",
        "):",
        "  pass",
    )
    assert adjusted_lines([(3, 3)], original, modified) == [(6, 6)]


def test_range_spanning_unchanged_and_changed_lines():
    modified = src("a", "b", "c", "D1", "D2", "e")
    assert adjusted_lines([(2, 4)], ORIGINAL, modified) == [(2, 5)]


def test_fully_deleted_block_range_is_dropped():
    modified = src("a", "e")
    # "b".."d" removed entirely: the block maps to an empty modified range.
    assert adjusted_lines([(2, 4)], ORIGINAL, modified) == []


def test_single_range_with_equal_length_change_inside():
    modified = src("a", "B", "c", "d", "e")
    assert adjusted_lines([(2, 2)], ORIGINAL, modified) == [(2, 2)]


# ---------- Sorting ----------

def test_ranges_are_returned_sorted():
    modified = src("x", "a", "b", "c", "d", "e")
    assert adjusted_lines([(4, 5), (1, 2)], ORIGINAL, modified) == [(2, 3), (5, 6)]


def test_overlapping_ranges_both_kept():
    assert adjusted_lines([(1, 3), (2, 4)], ORIGINAL, ORIGINAL) == [(1, 3), (2, 4)]


def test_duplicate_ranges_kept():
    assert adjusted_lines([(2, 2), (2, 2)], ORIGINAL, ORIGINAL) == [(2, 2), (2, 2)]


# ---------- Fast path: several ranges, equal-length edits inside them ----------

def test_equal_length_edits_inside_ranges_keep_ranges():
    modified = src("A", "b", "c", "D", "e")
    assert adjusted_lines([(4, 4), (1, 1)], ORIGINAL, modified) == [(1, 1), (4, 4)]


def test_repeated_text_does_not_move_ranges():
    original = src("x", "x", "x", "x")
    modified = src("y", "x", "x", "y")
    assert adjusted_lines([(1, 1), (4, 4)], original, modified) == [(1, 1), (4, 4)]


def test_fast_path_not_used_when_edit_outside_ranges():
    modified = src("A", "b", "C", "d", "e")
    # Line 3 changed but is not selected, so the diff-based path is used.
    assert adjusted_lines([(1, 1), (5, 5)], ORIGINAL, modified) == [(1, 1), (5, 5)]


def test_fast_path_not_used_when_lengths_differ():
    modified = src("A", "b", "c", "d", "e", "f")
    assert adjusted_lines([(1, 1), (5, 5)], ORIGINAL, modified) == [(1, 1), (5, 5)]


def test_fast_path_returns_sorted_copy():
    lines = [(3, 3), (1, 1)]
    result = adjusted_lines(lines, ORIGINAL, ORIGINAL)
    assert result == [(1, 1), (3, 3)]
    assert lines == [(3, 3), (1, 1)]


def test_fast_path_accepts_set_input():
    modified = src("A", "b", "c", "d", "E")
    assert adjusted_lines({(5, 5), (1, 1)}, ORIGINAL, modified) == [(1, 1), (5, 5)]


# ---------- Out-of-range and invalid ranges ----------

def test_range_beyond_end_is_dropped():
    assert adjusted_lines([(10, 12)], ORIGINAL, ORIGINAL) == []


def test_range_ending_beyond_end_is_dropped():
    assert adjusted_lines([(4, 10)], ORIGINAL, ORIGINAL) == []


def test_invalid_range_dropped_valid_one_kept():
    assert adjusted_lines([(1, 2), (10, 12)], ORIGINAL, ORIGINAL) == [(1, 2)]


def test_zero_line_number_is_dropped():
    assert adjusted_lines([(0, 1)], ORIGINAL, ORIGINAL) == []


def test_negative_line_numbers_are_dropped():
    assert adjusted_lines([(-3, -1)], ORIGINAL, ORIGINAL) == []


def test_reversed_range_is_dropped():
    assert adjusted_lines([(3, 2)], ORIGINAL, ORIGINAL) == []


def test_reversed_range_dropped_among_valid_ones():
    assert adjusted_lines([(1, 1), (4, 2)], ORIGINAL, ORIGINAL) == [(1, 1)]


def test_empty_sources_drop_all_ranges():
    assert adjusted_lines([(1, 1)], "", "") == []


def test_source_without_trailing_newline():
    assert adjusted_lines([(2, 2)], "a\nb", "a\nb") == [(2, 2)]


# ---------- Input handling ----------

def test_tuple_of_ranges_input():
    assert adjusted_lines(((2, 3),), ORIGINAL, ORIGINAL) == [(2, 3)]


def test_input_list_not_modified():
    lines = [(4, 4), (1, 1)]
    modified = src("x", "a", "b", "c", "d", "e")
    adjusted_lines(lines, ORIGINAL, modified)
    assert lines == [(4, 4), (1, 1)]


# ---------- Invalid inputs ----------

def test_none_lines_raises_type_error():
    with pytest.raises(TypeError):
        adjusted_lines(None, ORIGINAL, ORIGINAL)


def test_malformed_range_raises():
    with pytest.raises((TypeError, ValueError)):
        adjusted_lines([(1,)], ORIGINAL, ORIGINAL)


def test_none_source_raises():
    with pytest.raises((TypeError, AttributeError)):
        adjusted_lines([(1, 1), (2, 2)], None, ORIGINAL)


def test_string_line_numbers_raise_type_error():
    with pytest.raises(TypeError):
        adjusted_lines([("1", "2")], ORIGINAL, ORIGINAL)


def test_missing_arguments_raise_type_error():
    with pytest.raises(TypeError):
        adjusted_lines([(1, 1)], ORIGINAL)


# ---------- Parametrized table ----------

@pytest.mark.parametrize(
    "lines, modified, expected",
    [
        ([(1, 1)], src("a", "b", "c", "d", "e"), [(1, 1)]),
        ([(1, 1)], src("z", "a", "b", "c", "d", "e"), [(2, 2)]),
        ([(5, 5)], src("a", "c", "d", "e"), [(4, 4)]),
        ([(2, 2)], src("a", "B", "B", "c", "d", "e"), [(2, 3)]),
        ([(1, 5)], src("a", "b", "c", "d", "e", "f"), [(1, 5)]),
        ([(6, 6)], src("a", "b", "c", "d", "e"), []),
    ],
)
def test_adjusted_lines_table(lines, modified, expected):
    assert adjusted_lines(lines, ORIGINAL, modified) == expected
