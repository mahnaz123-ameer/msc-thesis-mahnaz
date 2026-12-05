import pytest

from rich.filesize import decimal


def test_zero_bytes():
    assert decimal(0) == "0 bytes"


def test_one_byte_is_singular():
    assert decimal(1) == "1 byte"


def test_small_number_of_bytes():
    assert decimal(2) == "2 bytes"


def test_just_below_kilobyte():
    assert decimal(999) == "999 bytes"


def test_exactly_one_kilobyte():
    assert decimal(1000) == "1.0 kB"


def test_docstring_example():
    assert decimal(30000) == "30.0 kB"


def test_docstring_example_with_precision_and_separator():
    assert decimal(30000, precision=2, separator="") == "30.00kB"


def test_megabytes():
    assert decimal(1_500_000) == "1.5 MB"


def test_gigabytes():
    assert decimal(2_000_000_000) == "2.0 GB"


def test_terabytes():
    assert decimal(10**12) == "1.0 TB"


def test_yottabytes():
    assert decimal(10**24) == "1.0 YB"


def test_precision_zero():
    assert decimal(2000, precision=0) == "2 kB"


def test_higher_precision():
    assert decimal(1234567, precision=3) == "1.235 MB"


def test_custom_separator():
    assert decimal(5000, separator="_") == "5.0_kB"


def test_uses_powers_of_1000_not_1024():
    assert decimal(1024) == "1.0 kB"


def test_string_size_raises_type_error():
    with pytest.raises(TypeError):
        decimal("1000")


def test_none_size_raises_type_error():
    with pytest.raises(TypeError):
        decimal(None)


def test_precision_must_be_keyword():
    with pytest.raises(TypeError):
        decimal(1000, 2)
