import pytest
from click.formatting import measure_table


def test_measure_table_normal():
    rows = [("a", "longer"), ("longer_col", "b")]
    assert measure_table(rows) == (10, 6)


def test_measure_table_empty():
    assert measure_table([]) == ()


def test_measure_table_varying_row_lengths():
    rows = [("abc",), ("a", "12345"), ("ab", "12", "xyz")]
    assert measure_table(rows) == (3, 5, 3)


def test_measure_table_ansi_codes_ignored_in_width():
    rows = [("\x1b[31mred\x1b[0m", "ok")]
    assert measure_table(rows) == (3, 2)


def test_measure_table_invalid_input():
    with pytest.raises(TypeError):
        measure_table(None)
