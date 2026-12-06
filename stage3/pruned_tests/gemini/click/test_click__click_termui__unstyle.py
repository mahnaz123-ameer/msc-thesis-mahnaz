import pytest
from click.termui import unstyle


def test_unstyle_plain_text():
    """Test that plain text remains completely unchanged."""
    text = "Hello, World!"
    assert unstyle(text) == "Hello, World!"






def test_unstyle_empty_string():
    """Test handling of an empty string."""
    assert unstyle("") == ""




def test_unstyle_non_string_input():
    """Test that passing non-string inputs raises an appropriate TypeError."""
    with pytest.raises(TypeError):
        unstyle(None)  # type: ignore

    with pytest.raises(TypeError):
        unstyle(123)  # type: ignore
