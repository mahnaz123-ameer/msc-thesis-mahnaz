import pytest

from black.ranges import adjusted_lines


def test_empty_line_ranges_returns_empty_list():
    result = adjusted_lines([], "a = 1\n", "a = 2\n")

    assert result == []


def test_single_unchanged_line_range():
    source = "a = 1\nb = 2\nc = 3\n"

    result = adjusted_lines([(1, 1)], source, source)

    assert result == [(1, 1)]




def test_multiple_unchanged_ranges_are_sorted():
    source = "a = 1\nb = 2\nc = 3\nd = 4\n"

    result = adjusted_lines([(3, 3), (1, 1)], source, source)

    assert result == [(1, 1), (3, 3)]


def test_multiple_ranges_with_equal_line_count_edits():
    original = "a = 1\nb = 2\nc = 3\n"
    modified = "a = 10\nb = 2\nc = 30\n"

    result = adjusted_lines([(1, 1), (3, 3)], original, modified)

    assert result == [(1, 1), (3, 3)]




def test_line_range_adjusted_after_line_insertion():
    original = "a = 1\nb = 2\nc = 3\n"
    modified = "new = 0\na = 1\nb = 2\nc = 3\n"

    result = adjusted_lines([(2, 3)], original, modified)

    assert result == [(3, 4)]




def test_range_expands_to_cover_changed_block():
    original = "a = 1\nb = 2\nc = 3\n"
    modified = "a = 1\nx = 10\ny = 20\nc = 3\n"

    result = adjusted_lines([(2, 2)], original, modified)

    assert result == [(2, 3)]






def test_range_with_changes_after_selected_lines():
    original = "a = 1\nb = 2\nc = 3\n"
    modified = "a = 1\nb = 2\nc = 30\n"

    result = adjusted_lines([(1, 2)], original, modified)

    assert result == [(1, 2)]




def test_multiple_ranges_with_insertions():
    original = "a = 1\nb = 2\nc = 3\nd = 4\n"
    modified = "a = 1\nx = 0\nb = 2\nc = 3\ny = 0\nd = 4\n"

    result = adjusted_lines([(2, 2), (4, 4)], original, modified)

    assert result == [(3, 3), (6, 6)]






def test_unsorted_ranges_return_sorted_results():
    source = "a = 1\nb = 2\nc = 3\nd = 4\n"

    result = adjusted_lines([(4, 4), (2, 2), (1, 1)], source, source)

    assert result == [(1, 1), (2, 2), (4, 4)]




def test_range_at_last_line():
    source = "a = 1\nb = 2\n"

    result = adjusted_lines([(2, 2)], source, source)

    assert result == [(2, 2)]








def test_invalid_negative_line_range_is_ignored():
    result = adjusted_lines([(-1, 1)], "a = 1\nb = 2\n", "a = 1\nb = 2\n")

    assert result == []


def test_invalid_reversed_range_is_ignored():
    result = adjusted_lines([(3, 1)], "a = 1\nb = 2\nc = 3\n", "a = 1\nb = 2\nc = 3\n")

    assert result == []




def test_range_with_end_beyond_original_source_is_ignored():
    result = adjusted_lines([(1, 10)], "a = 1\nb = 2\n", "a = 1\nb = 2\n")

    assert result == []


def test_none_lines_raises_type_error():
    with pytest.raises(TypeError):
        adjusted_lines(None, "a = 1\n", "a = 2\n")


def test_none_original_source_raises_attribute_error():
    with pytest.raises(AttributeError):
        adjusted_lines([(1, 1)], None, "a = 1\n")


def test_none_modified_source_raises_attribute_error():
    with pytest.raises(AttributeError):
        adjusted_lines([(1, 1)], "a = 1\n", None)


def test_invalid_string_source_type_raises_error():
    with pytest.raises((AttributeError, TypeError)):
        adjusted_lines([(1, 1)], 123, "a = 1\n")


def test_invalid_modified_source_type_raises_error():
    with pytest.raises((AttributeError, TypeError)):
        adjusted_lines([(1, 1)], "a = 1\n", 123)


def test_invalid_range_structure_raises_error():
    with pytest.raises((TypeError, ValueError)):
        adjusted_lines([(1,)], "a = 1\n", "a = 1\n")


def test_invalid_range_values_raise_error():
    with pytest.raises((TypeError, ValueError)):
        adjusted_lines([("1", "2")], "a = 1\n", "a = 1\n")




def test_multiple_ranges_with_different_line_counts():
    original = "a = 1\nb = 2\nc = 3\nd = 4\n"
    modified = "a = 1\nx = 0\nb = 2\nc = 3\n"

    result = adjusted_lines([(2, 2), (4, 4)], original, modified)

    assert result == [(3, 3)]


def test_identical_sources_return_original_ranges():
    source = "a = 1\nb = 2\nc = 3\n"

    ranges = [(1, 2), (3, 3)]

    result = adjusted_lines(ranges, source, source)

    assert result == sorted(ranges)






def test_source_with_multiple_insertions():
    original = "a = 1\nb = 2\nc = 3\n"
    modified = "x = 0\na = 1\ny = 0\nb = 2\nz = 0\nc = 3\n"

    result = adjusted_lines([(1, 1), (2, 2), (3, 3)], original, modified)

    assert result == [(2, 2), (4, 4), (6, 6)]


