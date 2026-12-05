import pytest
from rich.cells import cell_len
from rich.cells import set_cell_size


def test_pad_ascii():
    assert set_cell_size("abc", 5) == "abc  "


def test_crop_ascii():
    assert set_cell_size("abcdef", 3) == "abc"


def test_exact_ascii():
    assert set_cell_size("abc", 3) == "abc"


def test_zero_total_ascii():
    assert set_cell_size("abc", 0) == ""


def test_empty_text_padding():
    assert set_cell_size("", 4) == "    "


def test_wide_exact():
    assert set_cell_size("あい", 4) == "あい"


def test_wide_pad():
    assert set_cell_size("あい", 6) == "あい  "


def test_wide_crop_even():
    assert set_cell_size("あいう", 4) == "あい"


def test_wide_crop_odd_pads_with_space():
    result = set_cell_size("あいう", 3)
    assert cell_len(result) == 3
    assert result.startswith("あ")


def test_wide_total_zero():
    assert set_cell_size("あい", 0) == ""


def test_wide_negative_total():
    assert set_cell_size("あい", -2) == ""


@pytest.mark.parametrize("total", range(0, 10))
def test_result_has_requested_cell_length(total):
    assert cell_len(set_cell_size("aあbいc", total)) == total


def test_non_string_raises():
    with pytest.raises(TypeError):
        set_cell_size(None, 3)
