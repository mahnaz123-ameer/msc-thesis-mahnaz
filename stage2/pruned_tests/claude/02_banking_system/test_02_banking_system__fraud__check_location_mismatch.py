import pytest

from fraud import check_location_mismatch


def test_same_country_no_mismatch():
    assert check_location_mismatch("PK", "PK") is False


def test_different_country_mismatch():
    assert check_location_mismatch("PK", "US") is True


def test_full_country_names():
    assert check_location_mismatch("Pakistan", "Pakistan") is False
    assert check_location_mismatch("Pakistan", "Germany") is True


def test_case_sensitive_comparison():
    assert check_location_mismatch("pk", "PK") is True


def test_whitespace_counts_as_difference():
    assert check_location_mismatch("PK", "PK ") is True


def test_both_empty_strings():
    assert check_location_mismatch("", "") is False


def test_empty_vs_country():
    assert check_location_mismatch("", "PK") is True


def test_none_last_country():
    assert check_location_mismatch(None, "PK") is True


def test_both_none():
    assert check_location_mismatch(None, None) is False


def test_symmetric():
    assert check_location_mismatch("US", "UK") == check_location_mismatch("UK", "US")


def test_different_types_are_mismatch():
    assert check_location_mismatch(1, "1") is True


def test_returns_bool():
    assert isinstance(check_location_mismatch("A", "B"), bool)
