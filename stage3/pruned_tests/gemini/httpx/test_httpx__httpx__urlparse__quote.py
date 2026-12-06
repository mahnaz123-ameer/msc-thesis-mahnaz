import pytest
from httpx._urlparse import quote


def test_quote_preserves_existing_percent_escapes():
    assert quote("a%20b c", safe="") == "a%20b%20c"








def test_quote_invalid_input():
    with pytest.raises(TypeError):
        quote(None, safe="")  # type: ignore[arg-type]
