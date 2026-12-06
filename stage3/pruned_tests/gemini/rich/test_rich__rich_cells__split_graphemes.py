from types import SimpleNamespace
from unittest.mock import patch
import pytest

from rich.cells import split_graphemes


def _fake_table(narrow_to_wide: set[str] | None = None):
    return SimpleNamespace(narrow_to_wide=narrow_to_wide or set())


def _fake_char_size(char: str, _version: str = "auto") -> int:
    if char in ("\x00", "\n", "\u0301"):
        return 0
    if ord(char) >= 0x4E00:
        return 2
    return 1


def test_split_graphemes_ascii_and_wide_chars():
    with (
        patch("rich.cells.load_cell_table", return_value=_fake_table()),
        patch("rich.cells.get_character_cell_size", side_effect=_fake_char_size),
    ):
        spans, total = split_graphemes("ab中", unicode_version="15.1.0")

    assert spans == [(0, 1, 1), (1, 2, 1), (2, 3, 2)]
    assert total == 4


def test_split_graphemes_combining_zero_width_char_attaches_to_previous():
    with (
        patch("rich.cells.load_cell_table", return_value=_fake_table()),
        patch("rich.cells.get_character_cell_size", side_effect=_fake_char_size),
    ):
        spans, total = split_graphemes("e\u0301x")

    assert spans == [(0, 2, 1), (2, 3, 1)]
    assert total == 2


def test_split_graphemes_zwj_joins_next_char_and_handles_trailing_zwj():
    with (
        patch("rich.cells.load_cell_table", return_value=_fake_table()),
        patch("rich.cells.get_character_cell_size", side_effect=_fake_char_size),
    ):
        spans, total = split_graphemes("a\u200db")
        assert spans == [(0, 3, 1)]
        assert total == 1

        trailing_spans, trailing_total = split_graphemes("a\u200d")
        assert trailing_spans == [(0, 2, 1)]
        assert trailing_total == 1


def test_split_graphemes_variation_selector_16_expands_narrow_to_wide():
    table = _fake_table(narrow_to_wide={"★"})
    with (
        patch("rich.cells.load_cell_table", return_value=table),
        patch("rich.cells.get_character_cell_size", side_effect=_fake_char_size),
    ):
        spans, total = split_graphemes("★\ufe0f")

    assert spans == [(0, 2, 2)]
    assert total == 2


def test_split_graphemes_empty_and_leading_special_or_zero_width():
    with (
        patch("rich.cells.load_cell_table", return_value=_fake_table()),
        patch("rich.cells.get_character_cell_size", side_effect=_fake_char_size),
    ):
        assert split_graphemes("") == ([], 0)
        assert split_graphemes("\u200d") == ([(0, 1, 0)], 0)
        assert split_graphemes("\ufe0f") == ([(0, 1, 0)], 0)
        assert split_graphemes("\x00") == ([(0, 1, 0)], 0)


def test_split_graphemes_invalid_inputs_raise_expected_exceptions():
    with pytest.raises(TypeError):
        split_graphemes(None)  # type: ignore[arg-type]

    with pytest.raises(TypeError):
        split_graphemes("abc", unicode_version=["15.1.0"])  # type: ignore[arg-type]
