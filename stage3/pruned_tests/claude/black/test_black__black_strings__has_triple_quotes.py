import pytest

from black.strings import has_triple_quotes


@pytest.mark.parametrize("s", ['"""doc"""', "'''doc'''",  ])
def test_triple_quoted_strings(s):
    assert has_triple_quotes(s) is True








def test_mixed_quotes_not_triple():
    assert has_triple_quotes("\"\"'x") is False
    assert has_triple_quotes("''\"x") is False






def test_returns_bool():
    assert isinstance(has_triple_quotes('"""x"""'), bool)


def test_non_string_raises():
    with pytest.raises((TypeError, AttributeError)):
        has_triple_quotes(None)
