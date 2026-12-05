from unittest.mock import patch
import pytest

from rich._wrap import divide_line


def test_divide_line_normal_wrapping_at_word_boundaries():
    # "hello world foo" with width=11 -> "hello world" (11 cells), break at 12 ("foo")
    assert divide_line("hello world foo", width=11, fold=True) == [12]


def test_divide_line_all_words_fit_in_single_line():
    assert divide_line("short line", width=50, fold=True) == []


def test_divide_line_long_word_folded_when_fold_true():
    # "abcdefghij" with width=4 -> chops into ["abcd", "efgh", "ij"]
    # breaks at 4 and 8
    assert divide_line("abcdefghij", width=4, fold=True) == [4, 8]


def test_divide_line_long_word_cropped_when_fold_false():
    # "hi supercalifragilistic end" with width=6 and fold=False
    # "hi " fits (3 <= 6); "supercalifragilistic" (20 > 6) starts at 3 -> break at 3;
    # "end" (3) after offset 20 (6 - 20 = -14 < 3) with cell_offset and start -> break at 24
    assert divide_line("hi supercalifragilistic end", width=6, fold=False) == [3, 24]


def test_divide_line_empty_string_and_zero_width_edge_cases():
    assert divide_line("", width=10, fold=True) == []
    assert divide_line("abc def", width=0, fold=False) == [4]


def test_divide_line_word_at_start_zero_offset_does_not_break_at_zero():
    # First word longer than width starts at index 0: should not append 0
    assert divide_line("toolongword ok", width=5, fold=True) == [5, 10]
    assert divide_line("toolongword ok", width=5, fold=False) == [12]


def test_divide_line_invalid_inputs_raise_expected_exceptions():
    with pytest.raises(TypeError):
        divide_line(None, width=10)  # type: ignore[arg-type]

    with pytest.raises(TypeError):
        divide_line("hello world", width=None)  # type: ignore[arg-type]

    with patch("rich._wrap.words", side_effect=ValueError("bad words")):
        with pytest.raises(ValueError, match="bad words"):
            divide_line("abc", width=5)
