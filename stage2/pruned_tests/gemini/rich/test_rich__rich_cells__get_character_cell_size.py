from types import SimpleNamespace
from unittest.mock import patch
import pytest

from rich.cells import get_character_cell_size


@pytest.fixture(autouse=True)
def _clear_cell_size_cache():
    get_character_cell_size.cache_clear()
    yield
    get_character_cell_size.cache_clear()


def test_get_character_cell_size_ascii_and_c0_c1_control_chars():
    assert get_character_cell_size("a") == 1
    assert get_character_cell_size("\x00") == 0
    assert get_character_cell_size("\n") == 0
    assert get_character_cell_size("\x7f") == 0
    assert get_character_cell_size("\x85") == 0


def test_get_character_cell_size_table_lookup_and_wide_character():
    fake_table = SimpleNamespace(widths=[(0x0100, 0x01FF, 1), (0x4E00, 0x9FFF, 2)])

    with patch("rich.cells.load_cell_table", return_value=fake_table):
        assert get_character_cell_size("Ā", unicode_version="15.1.0") == 1
        assert get_character_cell_size("中", unicode_version="15.1.0") == 2


def test_get_character_cell_size_unlisted_gap_and_above_last_entry_default_to_one():
    fake_table = SimpleNamespace(widths=[(0x0100, 0x0110, 2)])

    with patch("rich.cells.load_cell_table", return_value=fake_table):
        assert get_character_cell_size("Ā", unicode_version="14.0.0") == 2
        assert get_character_cell_size("ÿ", unicode_version="14.0.0") == 1


def test_get_character_cell_size_invalid_inputs_raise_expected_exceptions():
    with pytest.raises(TypeError):
        get_character_cell_size("")

    with pytest.raises(TypeError):
        get_character_cell_size("ab")

    with pytest.raises(TypeError):
        get_character_cell_size(123)  # type: ignore[arg-type]

    with pytest.raises(TypeError):
        get_character_cell_size("a", unicode_version=["15.1.0"])  # type: ignore[arg-type]
