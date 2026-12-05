import pytest
from click.formatting import measure_table


def test_single_row():
    assert measure_table([("abc", "de")]) == (3, 2)


def test_multiple_rows_max_width():
    rows = [("a", "long text"), ("longer", "x")]
    assert measure_table(rows) == (6, 9)


def test_empty_rows():
    assert measure_table([]) == ()


def test_empty_strings():
    assert measure_table([("", "")]) == (0, 0)


def test_uneven_row_lengths():
    rows = [("a",), ("bb", "ccc"), ("d", "e", "ffff")]
    assert measure_table(rows) == (2, 3, 4)


def test_ansi_codes_ignored():
    rows = [("\x1b[31mred\x1b[0m", "x")]
    assert measure_table(rows) == (3, 1)


def test_unicode_characters():
    rows = [("héllo", "ü")]
    assert measure_table(rows) == (5, 1)


def test_generator_input():
    rows = ((str(i), "x" * i) for i in range(4))
    assert measure_table(rows) == (1, 3)


def test_returns_tuple():
    assert isinstance(measure_table([("a", "b")]), tuple)


def test_empty_row_tuple():
    assert measure_table([()]) == ()


def test_none_raises():
    with pytest.raises(TypeError):
        measure_table(None)


def test_non_string_cell_raises():
    with pytest.raises(TypeError):
        measure_table([(1, 2)])
