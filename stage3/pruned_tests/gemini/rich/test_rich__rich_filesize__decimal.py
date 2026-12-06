import pytest
from rich.filesize import decimal


def test_decimal_bytes():
    # Sizes less than 1 kB should return bytes
    assert decimal(0) == "0 B"
    assert decimal(500) == "500 B"
    assert decimal(999) == "999 B"


def test_decimal_kilobytes():
    assert decimal(1000) == "1.0 kB"
    assert decimal(30000) == "30.0 kB"
    assert decimal(999999) == "1000.0 kB"


def test_decimal_larger_units():
    assert decimal(1_000_000) == "1.0 MB"
    assert decimal(1_000_000_000) == "1.0 GB"
    assert decimal(1_000_000_000_000) == "1.0 TB"
    assert decimal(1_000_000_000_000_000) == "1.0 PB"
    assert decimal(1_000_000_000_000_000_000) == "1.0 EB"
    assert decimal(1_000_000_000_000_000_000_000) == "1.0 ZB"
    assert decimal(1_000_000_000_000_000_000_000_000) == "1.0 YB"


def test_decimal_precision():
    assert decimal(1234567, precision=0) == "1 MB"
    assert decimal(1234567, precision=2) == "1.23 MB"
    assert decimal(1234567, precision=4) == "1.2346 MB"
    assert decimal(1000, precision=None) == "1.0 kB"


def test_decimal_separator():
    assert decimal(30000, separator="") == "30.0kB"
    assert decimal(30000, separator="-") == "30.0-kB"
    assert decimal(30000, separator=None) == "30.0kB"


def test_decimal_negative_sizes():
    # Depending on implementation, negative sizes might be handled as absolute or with sign
    assert decimal(-1000) == "-1.0 kB"
    assert decimal(-500) == "-500 B"
