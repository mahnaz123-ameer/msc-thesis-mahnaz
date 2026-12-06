import pytest
from black.strings import count_chars_in_width




def test_count_chars_in_width_ascii_exact():
    assert count_chars_in_width("hello", 5) == 5


def test_count_chars_in_width_ascii_truncated():
    assert count_chars_in_width("hello", 3) == 3






def test_count_chars_in_width_wide_cjk_chars():
    # Each CJK character has width 2
    assert count_chars_in_width("你好世界", 4) == 2
    assert count_chars_in_width("你好世界", 5) == 2


def test_count_chars_in_width_invalid_input():
    with pytest.raises(TypeError):
        count_chars_in_width(None, 5)  # type: ignore[arg-type]
