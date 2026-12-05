import pytest
import requests
from requests.utils import default_user_agent


def test_default_name():
    assert default_user_agent().startswith("python-requests/")


def test_default_includes_version():
    assert default_user_agent() == f"python-requests/{requests.__version__}"


def test_custom_name():
    assert default_user_agent("my-client") == f"my-client/{requests.__version__}"


def test_custom_name_keyword():
    assert default_user_agent(name="bot").startswith("bot/")


def test_returns_string():
    assert isinstance(default_user_agent(), str)


def test_version_part_not_empty():
    name, _, version = default_user_agent().partition("/")
    assert name == "python-requests"
    assert version != ""


def test_empty_name():
    assert default_user_agent("") == f"/{requests.__version__}"


def test_name_with_slash_and_spaces():
    assert default_user_agent("a b/c") == f"a b/c/{requests.__version__}"


def test_non_string_name_is_formatted():
    assert default_user_agent(123) == f"123/{requests.__version__}"


def test_none_name_is_formatted():
    assert default_user_agent(None) == f"None/{requests.__version__}"


def test_too_many_arguments_raises_type_error():
    with pytest.raises(TypeError):
        default_user_agent("a", "b")
