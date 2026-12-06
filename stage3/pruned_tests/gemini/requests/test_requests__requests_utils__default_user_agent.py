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








def test_default_user_agent_invalid_type():
    """Test default_user_agent with non-string inputs to check behavior (e.g., TypeError)."""
    with pytest.raises(TypeError):
        default_user_agent(None)  # type: ignore

    with pytest.raises(TypeError):
        default_user_agent(123)  # type: ignore
