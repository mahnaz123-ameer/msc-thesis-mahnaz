import string

import pytest

from black.handle_ipynb_magics import create_token


def test_single_char_is_letter():
    for _ in range(50):
        t = create_token(1)
        assert len(t) == 1
        assert t in string.ascii_letters


@pytest.mark.parametrize("n", [2, 3])
def test_short_tokens_start_with_underscore(n):
    allowed = set(string.ascii_letters + string.digits + "_")
    for _ in range(50):
        t = create_token(n)
        assert len(t) == n
        assert t[0] == "_"
        assert set(t) <= allowed


@pytest.mark.parametrize("n", [4, 5, 6, 7, 8, 10, 16, 18, 25, 100])
def test_long_tokens_are_bytes_literals(n):
    t = create_token(n)
    assert t.startswith('b"')
    assert t.endswith('"')
    inner = t[2:-1]
    assert all(c in "0123456789abcdef" for c in inner)


@pytest.mark.parametrize("n", [5, 6, 7, 8, 9, 10, 15, 16, 18, 31, 32, 100])
def test_long_token_length_matches(n):
    assert len(create_token(n)) == n


def test_token_is_valid_python_expression():
    import ast

    for n in (1, 2, 3, 6, 20):
        ast.parse(create_token(n))


def test_tokens_are_random():
    tokens = {create_token(20) for _ in range(20)}
    assert len(tokens) > 1


def test_zero_raises_assertion():
    with pytest.raises(AssertionError):
        create_token(0)


def test_negative_raises_assertion():
    with pytest.raises(AssertionError):
        create_token(-5)


def test_returns_str():
    assert isinstance(create_token(10), str)
