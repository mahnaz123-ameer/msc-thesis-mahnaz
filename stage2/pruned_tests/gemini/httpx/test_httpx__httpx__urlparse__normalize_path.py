import pytest
from httpx._urlparse import normalize_path


@pytest.mark.parametrize(
    "raw,expected",
    [
        ("", ""),
        ("/a/b/c", "/a/b/c"),
        ("/a/b.txt", "/a/b.txt"),
        ("/path/./to/somewhere/..", "/path/to"),
        ("/a/b/../../c", "/c"),
        ("/../a", "/a"),
        ("/a/.", "/a"),
        ("a/./b/../c", "a/c"),
    ],
)
def test_normalize_path(raw, expected):
    assert normalize_path(raw) == expected


def test_normalize_path_invalid_input():
    with pytest.raises(TypeError):
        normalize_path(None)  # type: ignore[arg-type]
