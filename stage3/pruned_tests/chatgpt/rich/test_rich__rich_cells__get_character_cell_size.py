import pytest

from rich.cells import get_character_cell_size








def test_space_has_one_cell():
    assert get_character_cell_size(" ") == 1


def test_ascii_control_characters_have_zero_width():
    for codepoint in range(1, 32):
        assert get_character_cell_size(chr(codepoint)) == 0


def test_null_character_has_zero_width():
    assert get_character_cell_size("\0") == 0


def test_delete_character_has_zero_width():
    assert get_character_cell_size("\x7f") == 0


def test_c1_control_characters_have_zero_width():
    for codepoint in range(0x80, 0xA0):
        assert get_character_cell_size(chr(codepoint)) == 0




def test_cjk_character_has_two_cells():
    assert get_character_cell_size("界") == 2






















def test_character_above_unicode_table_has_one_cell():
    assert get_character_cell_size(chr(0x10FFFF)) == 1


def test_character_outside_table_range_has_one_cell():
    assert get_character_cell_size(chr(0xE000)) == 1


def test_latest_unicode_version_returns_integer():
    result = get_character_cell_size("A", "latest")
    assert isinstance(result, int)
    assert result in (0, 1, 2)






def test_same_character_and_version_return_same_result():
    first = get_character_cell_size("界", "latest")
    second = get_character_cell_size("界", "latest")
    assert first == second


def test_empty_string_raises_type_error():
    with pytest.raises(TypeError):
        get_character_cell_size("")


def test_multiple_characters_raise_type_error():
    with pytest.raises(TypeError):
        get_character_cell_size("hello")


def test_none_character_raises_type_error():
    with pytest.raises(TypeError):
        get_character_cell_size(None)


def test_integer_character_raises_type_error():
    with pytest.raises(TypeError):
        get_character_cell_size(65)


def test_non_string_unicode_version_raises_error():
    with pytest.raises((TypeError, AttributeError)):
        get_character_cell_size("A", 15)


def test_none_unicode_version_raises_error():
    with pytest.raises((TypeError, AttributeError)):
        get_character_cell_size("A", None)
