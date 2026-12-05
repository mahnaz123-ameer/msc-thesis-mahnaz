import pytest

import black.handle_ipynb_magics as him
from black.handle_ipynb_magics import get_token


def test_token_same_length_as_magic():
    magic = "%matplotlib inline"
    token = get_token("x = 1", magic)
    assert len(token) == len(magic)


@pytest.mark.parametrize("magic", ["%time", "!ls", "%%bash", "%load_ext autoreload", "?x"])
def test_length_matches_various_magics(magic):
    assert len(get_token("", magic)) == len(magic)


def test_token_not_in_src():
    src = "print('hello')"
    token = get_token(src, "%matplotlib inline")
    assert token not in src


def test_token_not_in_existing_tokens():
    existing = {get_token("", "%matplotlib inline") for _ in range(5)}
    token = get_token("", "%matplotlib inline", existing)
    assert token not in existing


def test_retries_when_token_collides(monkeypatch):
    seq = iter(['b"aaaa"', 'b"aaaa"', 'b"bbbb"'])
    monkeypatch.setattr(him, "create_token", lambda n: next(seq))
    token = get_token('x = b"aaaa"', "%abcdef")
    assert token == 'b"bbbb"'


def test_retries_when_in_existing(monkeypatch):
    seq = iter(['b"aaaa"', 'b"cccc"'])
    monkeypatch.setattr(him, "create_token", lambda n: next(seq))
    token = get_token("", "%abcdef", ['b"aaaa"'])
    assert token == 'b"cccc"'


def test_raises_after_too_many_collisions(monkeypatch):
    monkeypatch.setattr(him, "create_token", lambda n: "XX")
    with pytest.raises(AssertionError, match="INTERNAL ERROR"):
        get_token("XX", "%ab")


def test_error_message_contains_magic(monkeypatch):
    monkeypatch.setattr(him, "create_token", lambda n: "XX")
    with pytest.raises(AssertionError) as exc:
        get_token("XX", "%mymagic")
    assert "%mymagic" in str(exc.value)


def test_empty_magic_asserts():
    with pytest.raises(AssertionError):
        get_token("src", "")


def test_single_char_magic():
    token = get_token("", "!")
    assert len(token) == 1
    assert token.isalpha()


def test_returns_str():
    assert isinstance(get_token("", "%%timeit"), str)
