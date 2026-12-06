from types import SimpleNamespace
from unittest.mock import patch
import pytest

from black.ranges import adjusted_lines


def _mapping(
    original_start: int,
    original_end: int,
    modified_start: int,
    modified_end: int,
    is_changed_block: bool,
):
    return SimpleNamespace(
        original_start=original_start,
        original_end=original_end,
        modified_start=modified_start,
        modified_end=modified_end,
        is_changed_block=is_changed_block,
    )


def test_adjusted_lines_unchanged_range_shifts_offset():
    original = "a = 1\nb = 2\nc = 3\n"
    modified = "# header\na = 1\nb = 2\nc = 3\n"
    mappings = [
        _mapping(1, 1, 1, 1, True),
        _mapping(1, 3, 2, 4, False),
    ]

    def fake_find_index(line, _mappings, start_idx):
        for i in range(start_idx, len(_mappings)):
            m = _mappings[i]
            if m.original_start <= line <= m.original_end:
                return i
        return len(_mappings)

    with (
        patch("black.ranges._calculate_lines_mappings", return_value=mappings),
        patch("black.ranges._find_lines_mapping_index", side_effect=fake_find_index),
        patch("black.ranges.is_valid_line_range", return_value=True),
    ):
        result = adjusted_lines([(2, 3)], original, modified)

    assert result == [(3, 4)]


def test_adjusted_lines_expands_when_hitting_changed_block():
    original = "def f(x,y):\n    return x+y\n"
    modified = "def f(\n    x,\n    y,\n):\n    return x + y\n"
    mappings = [_mapping(1, 2, 1, 5, True)]

    with (
        patch("black.ranges._calculate_lines_mappings", return_value=mappings),
        patch("black.ranges._find_lines_mapping_index", return_value=0),
        patch("black.ranges.is_valid_line_range", return_value=True),
    ):
        result = adjusted_lines([(1, 2)], original, modified)

    assert result == [(1, 5)]


def test_adjusted_lines_multiple_ranges_equal_line_count_fast_path():
    original = "x=1\ny=2\nz=3\n"
    modified = "x=9\ny=2\nz=8\n"

    with patch("black.ranges._calculate_lines_mappings") as calc_mock:
        result = adjusted_lines([(3, 3), (1, 1)], original, modified)

    assert result == [(1, 1), (3, 3)]
    calc_mock.assert_not_called()


def test_adjusted_lines_empty_ranges_and_out_of_bounds_mapping():
    assert adjusted_lines([], "a = 1\n", "a = 1\n") == []

    with (
        patch("black.ranges._calculate_lines_mappings", return_value=[]),
        patch("black.ranges._find_lines_mapping_index", return_value=0),
    ):
        assert adjusted_lines([(1, 1)], "a = 1\n", "a = 1\n") == []


def test_adjusted_lines_filters_invalid_new_line_range():
    mappings = [_mapping(1, 1, 1, 1, False)]

    with (
        patch("black.ranges._calculate_lines_mappings", return_value=mappings),
        patch("black.ranges._find_lines_mapping_index", return_value=0),
        patch("black.ranges.is_valid_line_range", return_value=False),
    ):
        assert adjusted_lines([(1, 1)], "a = 1\n", "a = 1\n") == []


def test_adjusted_lines_invalid_inputs_raise_expected_exceptions():
    with pytest.raises(TypeError):
        adjusted_lines(None, "a = 1\n", "a = 1\n")  # type: ignore[arg-type]

    with pytest.raises(ValueError):
        adjusted_lines([(1,)], "a = 1\n", "a = 1\n")  # type: ignore[list-item]
