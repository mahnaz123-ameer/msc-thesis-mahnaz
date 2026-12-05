import pytest
from fastapi._body_limit import get_body_size_limit


def test_no_arguments_returns_none():
    assert get_body_size_limit() is None


def test_single_value():
    assert get_body_size_limit(100) == 100


def test_single_none():
    assert get_body_size_limit(None) is None


def test_all_none():
    assert get_body_size_limit(None, None, None) is None


def test_first_non_none_wins():
    assert get_body_size_limit(10, 20, 30) == 10


def test_skips_leading_none():
    assert get_body_size_limit(None, 20, 30) == 20


def test_last_value_when_others_none():
    assert get_body_size_limit(None, None, 5) == 5


def test_zero_is_not_skipped():
    assert get_body_size_limit(0, 100) == 0


def test_zero_after_none():
    assert get_body_size_limit(None, 0, 100) == 0


def test_negative_value_returned_as_is():
    assert get_body_size_limit(-1, 10) == -1


def test_large_value():
    big = 10**12
    assert get_body_size_limit(None, big) == big


def test_false_not_treated_as_none():
    assert get_body_size_limit(False, 10) is False


def test_non_int_returned_unchanged():
    assert get_body_size_limit("abc", 1) == "abc"


def test_unpacked_list():
    limits = [None, None, 42]
    assert get_body_size_limit(*limits) == 42


def test_keyword_argument_rejected():
    with pytest.raises(TypeError):
        get_body_size_limit(limit=5)
