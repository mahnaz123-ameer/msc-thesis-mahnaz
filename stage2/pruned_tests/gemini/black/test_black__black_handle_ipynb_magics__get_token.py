import pytest
from black.handle_ipynb_magics import get_token


def test_get_token_matches_magic_length():
    magic = "%matplotlib inline"
    tok = get_token("x = 1\n%matplotlib inline\n", magic)
    assert len(tok) == len(magic)


def test_get_token_avoids_src_and_existing_tokens(monkeypatch):
    candidates = iter(["_a", "_b", "_c"])
    monkeypatch.setattr("black.handle_ipynb_magics.create_token", lambda n: next(candidates))
    tok = get_token("x = _a", "ab", existing_tokens={"_b"})
    assert tok == "_c"


def test_get_token_raises_after_too_many_collisions(monkeypatch):
    monkeypatch.setattr("black.handle_ipynb_magics.create_token", lambda n: "_x")
    with pytest.raises(AssertionError, match="INTERNAL ERROR"):
        get_token("_x", "ab")


def test_get_token_empty_magic_raises():
    with pytest.raises(AssertionError):
        get_token("x = 1", "")
