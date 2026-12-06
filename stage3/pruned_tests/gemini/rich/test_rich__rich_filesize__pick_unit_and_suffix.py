import pytest
from rich.filesize import pick_unit_and_suffix


def test_pick_unit_and_suffix_decimal():
    suffixes = ["bytes", "kB", "MB", "GB"]
    assert pick_unit_and_suffix(0, suffixes, 1000) == (1, "bytes")
    assert pick_unit_and_suffix(500, suffixes, 1000) == (1, "bytes")
    assert pick_unit_and_suffix(1000, suffixes, 1000) == (1000, "kB")
    assert pick_unit_and_suffix(1500000, suffixes, 1000) == (1000000, "MB")
    assert pick_unit_and_suffix(10**12, suffixes, 1000) == (10**9, "GB")


def test_pick_unit_and_suffix_binary():
    suffixes = ["B", "KiB", "MiB"]
    assert pick_unit_and_suffix(1023, suffixes, 1024) == (1, "B")
    assert pick_unit_and_suffix(1024, suffixes, 1024) == (1024, "KiB")
    assert pick_unit_and_suffix(1024 * 1024, suffixes, 1024) == (1024 * 1024, "MiB")


def test_pick_unit_and_suffix_single_suffix():
    assert pick_unit_and_suffix(99999, ["B"], 1000) == (1, "B")


def test_pick_unit_and_suffix_empty_suffixes_raises():
    with pytest.raises(UnboundLocalError):
        pick_unit_and_suffix(100, [], 1000)
