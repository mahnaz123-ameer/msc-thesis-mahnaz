import pytest

from black.strings import has_triple_quotes


@pytest.mark.parametrize("s", ['"""doc"""', "'''doc'''", '"""', "'''"])
def test_triple_quoted_strings(s):
    assert has_triple_quotes(s) is True


@pytest.mark.parametrize("s", ['"x"', "'x'", '""', "''", 'abc', ""])
def test_not_triple_quoted(s):
    assert has_triple_quotes(s) is False


@pytest.mark.parametrize(
    "s", ['r"""x"""', "b'''x'''", 'f"""x"""', 'rb"""x"""', 'Rb"""x"""', 'U"""x"""', 'FR"""x"""']
)
def test_prefixed_triple_quoted(s):
    assert has_triple_quotes(s) is True


@pytest.mark.parametrize("s", ['r"x"', "b'x'", 'f""'])
def test_prefixed_single_quoted(s):
    assert has_triple_quotes(s) is False


def test_mixed_quotes_not_triple():
    assert has_triple_quotes("\"\"'x") is False
    assert has_triple_quotes("''\"x") is False


def test_leading_whitespace_not_stripped():
    assert has_triple_quotes(' """x"""') is False


def test_only_prefix_chars():
    assert has_triple_quotes("rb") is False


def test_returns_bool():
    assert isinstance(has_triple_quotes('"""x"""'), bool)


def test_non_string_raises():
    with pytest.raises((TypeError, AttributeError)):
        has_triple_quotes(None)
