import pytest
from rich.cells import set_cell_size


def test_set_cell_size_pad_ascii():
    assert set_cell_size("hi", 5) == "hi   "


def test_set_cell_size_crop_ascii():
    assert set_cell_size("hello world", 5) == "hello"


def test_set_cell_size_exact_ascii():
    assert set_cell_size("hello", 5) == "hello"


def test_set_cell_size_zero_or_negative():
    assert set_cell_size("hello", 0) == ""
    assert set_cell_size("日本語", 0) == ""
    assert set_cell_size("日本語", -1) == ""


def test_set_cell_size_wide_characters():
    # "日本" is 4 cells
    assert set_cell_size("日本", 4) == "日本"
    assert set_cell_size("日本", 6) == "日本  "
    assert set_cell_size("日本", 2) == "日"
    # Cropping in the middle of a wide character pads with space
    assert set_cell_size("日本", 3) == "日 "


def test_set_cell_size_empty_string():
    assert set_cell_size("", 3) == "   "
    assert set_cell_size("", 0) == ""
