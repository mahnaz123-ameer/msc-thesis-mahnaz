import pytest
from rich.filesize import pick_unit_and_suffix

DECIMAL = ["bytes", "kB", "MB", "GB", "TB"]
BINARY = ["bytes", "KiB", "MiB", "GiB"]


def test_zero_size():
    assert pick_unit_and_suffix(0, DECIMAL, 1000) == (1, "bytes")


def test_small_size():
    assert pick_unit_and_suffix(500, DECIMAL, 1000) == (1, "bytes")


def test_just_below_kilo():
    assert pick_unit_and_suffix(999, DECIMAL, 1000) == (1, "bytes")


def test_exact_kilo():
    assert pick_unit_and_suffix(1000, DECIMAL, 1000) == (1000, "kB")


def test_kilo_range():
    assert pick_unit_and_suffix(1500, DECIMAL, 1000) == (1000, "kB")


def test_mega():
    assert pick_unit_and_suffix(2_500_000, DECIMAL, 1000) == (1_000_000, "MB")


def test_giga():
    assert pick_unit_and_suffix(3 * 10**9, DECIMAL, 1000) == (10**9, "GB")


def test_larger_than_largest_suffix():
    assert pick_unit_and_suffix(10**20, DECIMAL, 1000) == (10**12, "TB")


def test_binary_base():
    assert pick_unit_and_suffix(1024, BINARY, 1024) == (1024, "KiB")
    assert pick_unit_and_suffix(1023, BINARY, 1024) == (1, "bytes")
    assert pick_unit_and_suffix(1024**2, BINARY, 1024) == (1024**2, "MiB")


def test_single_suffix():
    assert pick_unit_and_suffix(10**9, ["B"], 1000) == (1, "B")


def test_negative_size():
    assert pick_unit_and_suffix(-5, DECIMAL, 1000) == (1, "bytes")


def test_empty_suffixes_raises():
    with pytest.raises((UnboundLocalError, NameError)):
        pick_unit_and_suffix(100, [], 1000)


def test_non_numeric_size_raises():
    with pytest.raises(TypeError):
        pick_unit_and_suffix("100", DECIMAL, 1000)
