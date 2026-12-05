from typing import Any
import pytest

from black.output import style_output


def test_style_output_color_disabled(monkeypatch: pytest.MonkeyPatch) -> None:
    # Ensure _color_enabled returns False
    monkeypatch.setattr("black.output._color_enabled", lambda: False)
    
    result = style_output("hello", fg="red", bold=True)
    assert result == "hello"


def test_style_output_color_enabled(monkeypatch: pytest.MonkeyPatch) -> None:
    # Ensure _color_enabled returns True
    monkeypatch.setattr("black.output._color_enabled", lambda: True)
    
    # Mock the underlying `style` function to verify it's called with correct args
    mock_styled_message = "\x1b[31mbold hello\x1b[0m"
    def mock_style(message: str, **styles: Any) -> str:
        assert message == "hello"
        assert styles == {"fg": "red", "bold": True}
        return mock_styled_message

    monkeypatch.setattr("black.output.style", mock_style)
    
    result = style_output("hello", fg="red", bold=True)
    assert result == mock_styled_message


def test_style_output_no_styles(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr("black.output._color_enabled", lambda: True)
    
    def mock_style(message: str, **styles: Any) -> str:
        assert message == "test message"
        assert styles == {}
        return "styled"

    monkeypatch.setattr("black.output.style", mock_style)
    
    result = style_output("test message")
    assert result == "styled"


def test_style_output_empty_string(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr("black.output._color_enabled", lambda: False)
    
    result = style_output("", fg="blue")
    assert result == ""


def test_style_output_invalid_style_kwargs(monkeypatch: pytest.MonkeyPatch) -> None:
    # If style() raises a TypeError due to invalid style arguments, 
    # style_output should let it propagate when color is enabled.
    monkeypatch.setattr("black.output._color_enabled", lambda: True)
    
    def mock_style(message: str, **styles: Any) -> str:
        raise TypeError("Invalid style keyword argument")

    monkeypatch.setattr("black.output.style", mock_style)

    with pytest.raises(TypeError, match="Invalid style keyword argument"):
        style_output("hello", invalid_arg=True)
