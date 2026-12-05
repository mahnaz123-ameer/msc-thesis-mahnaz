import pytest

from black.ranges import sanitized_lines


SRC = "a\nb\nc\n"  # 3 lines


def test_empty_source_returns_empty():
    assert sanitized_lines([(1, 5)], "") == []


def test_empty_lines_returns_empty():
    assert sanitized_lines([], SRC) == []


def test_valid_range_unchanged():
    assert sanitized_lines([(1, 2)], SRC) == [(1, 2)]


def test_end_clamped_to_line_count():
    assert sanitized_lines([(2, 10)], SRC) == [(2, 3)]


def test_start_clamped_to_one():
    assert sanitized_lines([(-5, 2)], SRC) == [(1, 2)]


def test_zero_start_clamped():
    assert sanitized_lines([(0, 1)], SRC) == [(1, 1)]


def test_start_beyond_end_of_source_removed():
    assert sanitized_lines([(4, 10)], SRC) == []


def test_start_equal_to_line_count_kept():
    assert sanitized_lines([(3, 3)], SRC) == [(3, 3)]


def test_end_less_than_start_removed():
    assert sanitized_lines([(3, 2)], SRC) == []


def test_end_less_than_one_removed():
    assert sanitized_lines([(-5, 0)], SRC) == []


def test_no_trailing_newline_counts_last_line():
    assert sanitized_lines([(1, 10)], "a\nb") == [(1, 2)]


def test_single_line_no_newline():
    assert sanitized_lines([(1, 1)], "x") == [(1, 1)]


def test_single_line_with_newline():
    assert sanitized_lines([(1, 5), (2, 3)], "x\n") == [(1, 1)]


def test_multiple_ranges_mixed():
    lines = [(1, 1), (5, 6), (2, 100), (0, -1)]
    assert sanitized_lines(lines, SRC) == [(1, 1), (2, 3)]


def test_order_preserved():
    assert sanitized_lines([(3, 3), (1, 1)], SRC) == [(3, 3), (1, 1)]


def test_only_newline_source():
    assert sanitized_lines([(1, 1), (2, 2)], "\n") == [(1, 1)]


def test_invalid_range_shape_raises():
    with pytest.raises((TypeError, ValueError)):
        sanitized_lines([(1, 2, 3)], SRC)
