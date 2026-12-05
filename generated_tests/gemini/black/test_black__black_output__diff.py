import pytest
from black.output import diff


def test_diff_identical_strings_empty():
    assert diff("a = 1\n", "a = 1\n", "a.py", "b.py") == ""


def test_diff_simple_change():
    result = diff("a = 1\n", "a = 2\n", "orig.py", "new.py")
    assert "--- orig.py" in result
    assert "+++ new.py" in result
    assert "-a = 1" in result
    assert "+a = 2" in result


def test_diff_no_trailing_newline_marker():
    result = diff("a = 1", "a = 2", "orig.py", "new.py")
    assert "\\ No newline at end of file" in result


def test_diff_empty_to_nonempty():
    result = diff("", "x = 1\n", "a.py", "b.py")
    assert "+x = 1" in result


def test_diff_invalid_input_raises():
    with pytest.raises(TypeError):
        diff(None, "a", "a.py", "b.py")  # type: ignore[arg-type]
