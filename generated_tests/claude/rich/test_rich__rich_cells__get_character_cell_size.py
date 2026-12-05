import pytest

from rich.cells import get_character_cell_size


@pytest.fixture(autouse=True)
def clear_cache(monkeypatch):
    monkeypatch.delenv("UNICODE_VERSION", raising=False)
    get_character_cell_size.cache_clear()
    yield
    get_character_cell_size.cache_clear()


def test_ascii_letter_is_one_cell():
    assert get_character_cell_size("a") == 1


def test_space_is_one_cell():
    assert get_character_cell_size(" ") == 1


def test_printable_ascii_boundaries_are_one_cell():
    assert get_character_cell_size("\x20") == 1
    assert get_character_cell_size("\x7e") == 1


def test_null_character_is_zero_cells():
    assert get_character_cell_size("\0") == 0


@pytest.mark.parametrize("character", ["\x01", "\t", "\n", "\r", "\x1b", "\x1f"])
def test_c0_control_characters_are_zero_cells(character):
    assert get_character_cell_size(character) == 0


@pytest.mark.parametrize("character", ["\x7f", "\x80", "\x9f"])
def test_delete_and_c1_control_characters_are_zero_cells(character):
    assert get_character_cell_size(character) == 0


def test_first_character_after_c1_range_is_one_cell():
    assert get_character_cell_size("\xa0") == 1


def test_accented_latin_letter_is_one_cell():
    assert get_character_cell_size("é") == 1


def test_cjk_character_is_two_cells():
    assert get_character_cell_size("中") == 2


def test_hangul_syllable_is_two_cells():
    assert get_character_cell_size("한") == 2


def test_fullwidth_letter_is_two_cells():
    assert get_character_cell_size("Ａ") == 2


def test_emoji_is_two_cells():
    assert get_character_cell_size("😀") == 2


def test_combining_mark_is_zero_cells():
    assert get_character_cell_size("\u0301") == 0


def test_zero_width_joiner_is_zero_cells():
    assert get_character_cell_size("\u200d") == 0


def test_highest_codepoint_is_one_cell():
    assert get_character_cell_size("\U0010ffff") == 1


def test_latest_unicode_version():
    assert get_character_cell_size("中", "latest") == 2


def test_explicit_unicode_version():
    assert get_character_cell_size("中", "9.0.0") == 2


def test_invalid_unicode_version_falls_back_to_latest():
    assert get_character_cell_size("中", "invalid") == 2


def test_invalid_environment_version_falls_back_to_latest(monkeypatch):
    monkeypatch.setenv("UNICODE_VERSION", "invalid")
    assert get_character_cell_size("中") == 2


def test_repeated_call_uses_cache():
    assert get_character_cell_size("a") == 1
    assert get_character_cell_size("a") == 1
    assert get_character_cell_size.cache_info().hits == 1


def test_empty_string_raises_type_error():
    with pytest.raises(TypeError):
        get_character_cell_size("")


def test_multiple_characters_raise_type_error():
    with pytest.raises(TypeError):
        get_character_cell_size("ab")


def test_none_raises_type_error():
    with pytest.raises(TypeError):
        get_character_cell_size(None)


def test_integer_raises_type_error():
    with pytest.raises(TypeError):
        get_character_cell_size(65)


def test_unhashable_character_raises_type_error():
    with pytest.raises(TypeError):
        get_character_cell_size(["a"])
