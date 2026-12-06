import pytest
from httpx._urlparse import quote








def test_existing_escape_preserved():
    assert quote("a%20b", safe="") == "a%20b"
























def test_idempotent():
    once = quote("a b/c?d", safe="/")
    assert quote(once, safe="/") == once




def test_none_raises():
    with pytest.raises(TypeError):
        quote(None, safe="")
