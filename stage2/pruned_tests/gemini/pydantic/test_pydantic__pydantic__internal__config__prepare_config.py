from typing import Any
import pytest

from pydantic._internal._config import prepare_config
from pydantic.config import ConfigDict


def test_prepare_config_none() -> None:
    """Test that passing None returns a new empty ConfigDict."""
    result = prepare_config(None)
    assert isinstance(result, dict)
    assert result == {}


def test_prepare_config_standard_dict() -> None:
    """Test passing a standard dictionary containing valid config options."""
    input_dict = {"title": "TestModel", "str_to_lower": True}
    result = prepare_config(input_dict)
    
    assert isinstance(result, dict)
    assert result == input_dict


def test_prepare_config_config_dict() -> None:
    """Test passing an existing ConfigDict instance."""
    input_config: ConfigDict = {"extra": "allow", "frozen": True}
    result = prepare_config(input_config)
    
    assert isinstance(result, dict)
    assert result == input_config


def test_prepare_config_copy_behavior() -> None:
    """Test that the returned config is a copy and does not mutate the original dict."""
    input_dict = {"title": "Original"}
    result = prepare_config(input_dict)
    
    assert result is not input_dict
    
    # Mutating the result should not affect the original input dict
    result["title"] = "Modified"
    assert input_dict["title"] == "Original"


def test_prepare_config_empty_dict() -> None:
    """Test passing an empty dictionary."""
    input_dict: dict[str, Any] = {}
    result = prepare_config(input_dict)
    
    assert isinstance(result, dict)
    assert result == {}
    assert result is not input_dict
