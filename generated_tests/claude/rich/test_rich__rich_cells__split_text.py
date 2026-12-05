import pytest

from rich.cells import cell_len, split_text


def test_split_ascii_in_middle():
    assert split_text("hello world", 5) == ("hello", " world")


def test_split_at_zero():
    assert split_text("hello", 0) == ("", "hello")


def test_split_at_end():
    assert split_text("hello", 5) == ("hello", "")


def test_split_beyond_end():
    assert split_text("hello", 100) == ("hello", "")


def test_empty_string():
    assert split_text("", 3) == ("", "")


def test_split_wide_characters_on_boundary():
    assert split_text("你好", 2) == ("你", "好")


def test_split_inside_wide_character_uses_spaces():
    left, right = split_text("你好", 1)
    assert left == " "
    assert right == " 好"


def test_split_inside_wide_character_preserves_cell_widths():
    left, right = split_text("你好世界", 3)
    assert cell_len(left) == 3
    assert cell_len(right) == 5


def test_split_mixed_text():
    assert split_text("ab你好", 4) == ("ab你", "好")


def test_parts_join_to_original_on_boundary():
    text = "abc中文def"
    for position in (0, 1, 3, 5, 7, 10):
        left, right = split_text(text, position)
        assert left + right == text


def test_returns_tuple_of_two_strings():
    result = split_text("abc", 1)
    assert isinstance(result, tuple)
    assert len(result) == 2


def test_latest_unicode_version():
    assert split_text("你好", 2, "latest") == ("你", "好")


def test_none_raises_type_error():
    with pytest.raises(TypeError):
        split_text(None, 1)
