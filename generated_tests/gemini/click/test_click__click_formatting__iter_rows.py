import pytest
from click.formatting import iter_rows


def test_iter_rows_normal():
    # Rows have fewer elements than col_count, should be padded
    rows = [("a", "b"), ("c",)]
    col_count = 3
    result = list(iter_rows(rows, col_count))
    expected = [("a", "b", ""), ("c", "", "")]
    assert result == expected


def test_iter_rows_exact_match():
    # Rows already have length equal to col_count
    rows = [("a", "b", "c"), ("d", "e", "f")]
    col_count = 3
    result = list(iter_rows(rows, col_count))
    expected = [("a", "b", "c"), ("d", "e", "f")]
    assert result == expected


def test_iter_rows_exceed_col_count():
    # Rows have more elements than col_count (edge case: multiplication by negative int yields empty tuple)
    rows = [("a", "b", "c", "d"), ("e", "f")]
    col_count = 2
    result = list(iter_rows(rows, col_count))
    expected = [("a", "b", "c", "d"), ("e", "f")]
    assert result == expected


def test_iter_rows_empty_input():
    # Empty iterable of rows
    rows = []
    col_count = 3
    result = list(iter_rows(rows, col_count))
    expected = []
    assert result == expected


def test_iter_rows_empty_rows():
    # Rows are empty tuples, should be fully padded
    rows = [(), ()]
    col_count = 2
    result = list(iter_rows(rows, col_count))
    expected = [("", ""), ("", "")]
    assert result == expected


def test_iter_rows_zero_col_count():
    # col_count is 0
    rows = [("a", "b"), ("c",)]
    col_count = 0
    result = list(iter_rows(rows, col_count))
    expected = [("a", "b"), ("c",)]
    assert result == expected


def test_iter_rows_invalid_rows_type():
    # Passing non-iterable rows should raise TypeError
    with pytest.raises(TypeError):
        list(iter_rows(None, 3))  # type: ignore


def test_iter_rows_invalid_row_elements():
    # Rows containing non-tuple iterables or non-strings if strictly typed,
    # but the function itself uses '+' with tuples, so non-tuples will raise TypeError.
    rows = [["a", "b"]]  # type: ignore
    col_count = 3
    with pytest.raises(TypeError):
        list(iter_rows(rows, col_count))
