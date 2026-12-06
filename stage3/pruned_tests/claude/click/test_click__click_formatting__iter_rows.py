import types

import pytest

from click.formatting import iter_rows


def test_returns_generator():
    assert isinstance(iter_rows([("a", "b")], 2), types.GeneratorType)


def test_rows_already_full_unchanged():
    assert list(iter_rows([("a", "b"), ("c", "d")], 2)) == [("a", "b"), ("c", "d")]


def test_short_rows_padded_with_empty_strings():
    assert list(iter_rows([("a",)], 3)) == [("a", "", "")]


def test_mixed_length_rows():
    rows = [("a",), ("b", "c"), ("d", "e", "f")]
    assert list(iter_rows(rows, 3)) == [
        ("a", "", ""),
        ("b", "c", ""),
        ("d", "e", "f"),
    ]


def test_empty_tuple_row_padded():
    assert list(iter_rows([()], 2)) == [("", "")]


def test_empty_rows_iterable():
    assert list(iter_rows([], 3)) == []


def test_col_count_zero():
    assert list(iter_rows([("a", "b")], 0)) == [("a", "b")]


def test_row_longer_than_col_count_not_truncated():
    assert list(iter_rows([("a", "b", "c")], 2)) == [("a", "b", "c")]


def test_negative_col_count():
    assert list(iter_rows([("a",)], -5)) == [("a",)]


def test_generator_input_is_lazy():
    consumed = []

    def gen():
        for row in [("x",), ("y",)]:
            consumed.append(row)
            yield row

    it = iter_rows(gen(), 2)
    assert consumed == []
    assert next(it) == ("x", "")
    assert consumed == [("x",)]


def test_output_rows_are_tuples():
    for row in iter_rows([("a",), ("b", "c")], 2):
        assert isinstance(row, tuple)
        assert len(row) == 2


def test_list_row_raises_type_error():
    with pytest.raises(TypeError):
        list(iter_rows([["a", "b"]], 3))


def test_none_rows_raises_type_error():
    with pytest.raises(TypeError):
        list(iter_rows(None, 2))


def test_non_int_col_count_raises_type_error():
    with pytest.raises(TypeError):
        list(iter_rows([("a",)], "2"))
