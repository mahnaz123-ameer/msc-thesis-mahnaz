import pytest
from rich.cells import chop_cells


def test_chop_cells_ascii_normal():
    assert chop_cells("abcdef", 2) == ["ab", "cd", "ef"]
    assert chop_cells("abcdefg", 3) == ["abc", "def", "g"]


def test_chop_cells_empty_string():
    assert chop_cells("", 5) == []


def test_chop_cells_width_larger_than_text():
    assert chop_cells("hello", 10) == ["hello"]


def test_chop_cells_wide_characters():
    # Each CJK char has cell width 2
    assert chop_cells("日本語", 2) == ["日", "本", "語"]
    assert chop_cells("日本語", 3) == ["日", "本", "語"]
    assert chop_cells("日本語", 4) == ["日本", "語"]


def test_chop_cells_mixed_ascii_and_wide():
    assert chop_cells("a日b本", 3) == ["a日", "b本"]


def test_chop_cells_zero_width_raises():
    with pytest.raises(ValueError):
        chop_cells("abc", 0)
