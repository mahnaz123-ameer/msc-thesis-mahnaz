import os
import pytest
from flask.helpers import get_load_dotenv


@pytest.fixture(autouse=True)
def clean_env():
    """Ensure FLASK_SKIP_DOTENV is not set before and after each test."""
    env_key = "FLASK_SKIP_DOTENV"
    old_val = os.environ.get(env_key)
    if env_key in os.environ:
        del os.environ[env_key]
    yield
    if old_val is not None:
        os.environ[env_key] = old_val
    elif env_key in os.environ:
        del os.environ[env_key]


def test_get_load_dotenv_default_when_unset():
    # When FLASK_SKIP_DOTENV is not set, it should return the default value.
    assert get_load_dotenv(default=True) is True
    assert get_load_dotenv(default=False) is False


def test_get_load_dotenv_truthy_strings():
    # Truthy values for FLASK_SKIP_DOTENV mean "skip dotenv", so loading defaults is False.
    for val in ("1", "true", "yes", "TRUE", "Yes", "anything_else"):
        os.environ["FLASK_SKIP_DOTENV"] = val
        assert get_load_dotenv(default=True) is False
        assert get_load_dotenv(default=False) is False


def test_get_load_dotenv_falsy_strings():
    # Falsy values (0, false, no) for FLASK_SKIP_DOTENV mean "do not skip dotenv",
    # so loading defaults should be True.
    for val in ("0", "false", "no", "FALSE", "No"):
        os.environ["FLASK_SKIP_DOTENV"] = val
        assert get_load_dotenv(default=True) is True
        assert get_load_dotenv(default=False) is True


def test_get_load_dotenv_empty_string():
    # An empty string in FLASK_SKIP_DOTENV should be treated as unset (fallback to default).
    os.environ["FLASK_SKIP_DOTENV"] = ""
    assert get_load_dotenv(default=True) is True
    assert get_load_dotenv(default=False) is False
