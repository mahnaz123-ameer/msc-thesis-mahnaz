import pytest
from fastapi._body_limit import get_body_size_limit


def test_get_body_size_limit_returns_first_non_none():
    assert get_body_size_limit(None, 1024, 2048) == 1024


def test_get_body_size_limit_zero_is_not_skipped():
    assert get_body_size_limit(None, 0, 100) == 0


def test_get_body_size_limit_all_none():
    assert get_body_size_limit(None, None) is None


def test_get_body_size_limit_no_args():
    assert get_body_size_limit() is None
