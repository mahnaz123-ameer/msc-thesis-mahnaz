import pytest
from httpx._urlparse import normalize_path


@pytest.mark.parametrize(
    "raw,expected",
    [
        ("", ""),
        
        ("/a/b.txt", "/a/b.txt"),
        
        ("/a/b/../../c", "/c"),
        ("/../a", "/a"),
        ("/a/.", "/a"),
        
    ],
)
def test_normalize_path(raw, expected):
    assert normalize_path(raw) == expected


def test_normalize_path_invalid_input():
    with pytest.raises(TypeError):
        normalize_path(None)  # type: ignore[arg-type]
