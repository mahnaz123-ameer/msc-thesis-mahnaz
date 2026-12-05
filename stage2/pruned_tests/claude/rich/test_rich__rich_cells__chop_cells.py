import pytest
from rich.cells import cell_len
from rich.cells import chop_cells


def test_ascii_even_split():
    assert chop_cells("abcdef", 3) == ["abc", "def"]


def test_ascii_uneven_split():
    assert chop_cells("abcdefg", 3) == ["abc", "def", "g"]


def test_width_larger_than_text():
    assert chop_cells("abc", 10) == ["abc"]


def test_width_one():
    assert chop_cells("abc", 1) == ["a", "b", "c"]


def test_empty_text():
    assert chop_cells("", 5) == []


def test_wide_characters():
    assert chop_cells("あいう", 4) == ["あい", "う"]


def test_wide_characters_odd_width():
    assert chop_cells("あいう", 3) == ["あ", "い", "う"]


def test_mixed_width():
    result = chop_cells("aあbい", 3)
    assert "".join(result) == "aあbい"
    assert all(cell_len(line) <= 3 for line in result)


def test_lines_fit_width():
    text = "こんにちは世界 hello world"
    for width in (2, 3, 5, 7):
        lines = chop_cells(text, width)
        assert "".join(lines) == text
        assert all(cell_len(line) <= width for line in lines)


def test_wide_char_wider_than_width():
    result = chop_cells("あ", 1)
    assert "".join(result) == "あ"


def test_ascii_zero_width_raises():
    with pytest.raises(ValueError):
        chop_cells("abc", 0)


def test_non_string_raises():
    with pytest.raises(TypeError):
        chop_cells(None, 3)
