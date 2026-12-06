import pytest
from black.ranges import sanitized_lines


def test_sanitized_lines_empty_source():
    assert sanitized_lines([(1, 5)], "") == []


def test_sanitized_lines_empty_ranges():
    assert sanitized_lines([], "a\nb\n") == []


def test_sanitized_lines_clamps_bounds():
    src = "line1\nline2\nline3\n"
    assert sanitized_lines([(0, 10)], src) == [(1, 3)]


def test_sanitized_lines_no_trailing_newline():
    src = "line1\nline2"
    assert sanitized_lines([(1, 5)], src) == [(1, 2)]


def test_sanitized_lines_filters_out_of_range_and_inverted():
    src = "line1\nline2\n"
    ranges = [(5, 6), (2, 1), (0, 0), (1, 2)]
    assert sanitized_lines(ranges, src) == [(1, 2)]


def test_sanitized_lines_invalid_input():
    with pytest.raises(TypeError):
        sanitized_lines(None, "a\n")  # type: ignore[arg-type]
