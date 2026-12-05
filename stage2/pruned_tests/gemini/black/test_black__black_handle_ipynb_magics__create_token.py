import ast
import string
import pytest
from black.handle_ipynb_magics import create_token


def test_create_token_length_one():
    tok = create_token(1)
    assert len(tok) == 1
    assert tok in string.ascii_letters


@pytest.mark.parametrize("n", [2, 3])
def test_create_token_short_identifier(n):
    tok = create_token(n)
    assert len(tok) == n
    assert tok.startswith("_")
    assert tok.isidentifier()


@pytest.mark.parametrize("n", [4, 5, 10, 25])
def test_create_token_bytestring(n):
    tok = create_token(n)
    assert len(tok) == n
    assert tok.startswith('b"') and tok.endswith('"')
    val = ast.literal_eval(tok)
    assert isinstance(val, bytes)


@pytest.mark.parametrize("bad_n", [0, -1, -10])
def test_create_token_non_positive_raises(bad_n):
    with pytest.raises(AssertionError):
        create_token(bad_n)
