import pytest
from requests.utils import default_user_agent
from requests import __version__


def test_default_user_agent_default_argument():
    """Test default_user_agent with the default parameter value."""
    result = default_user_agent()
    expected = f"python-requests/{__version__}"
    assert result == expected


def test_default_user_agent_custom_name():
    """Test default_user_agent with a custom string name."""
    result = default_user_agent("my-custom-app")
    expected = f"my-custom-app/{__version__}"
    assert result == expected


def test_default_user_agent_empty_string():
    """Test default_user_agent with an empty string name."""
    result = default_user_agent("")
    expected = f"/{__version__}"
    assert result == expected


def test_default_user_agent_numeric_string():
    """Test default_user_agent with a numeric-like string name."""
    result = default_user_agent("12345")
    expected = f"12345/{__version__}"
    assert result == expected


def test_default_user_agent_special_characters():
    """Test default_user_agent with special characters and spaces in the name."""
    result = default_user_agent("My App (v1.0)")
    expected = f"My App (v1.0)/{__version__}"
    assert result == expected


def test_default_user_agent_invalid_type():
    """Test default_user_agent with non-string inputs to check behavior (e.g., TypeError)."""
    with pytest.raises(TypeError):
        default_user_agent(None)  # type: ignore

    with pytest.raises(TypeError):
        default_user_agent(123)  # type: ignore
