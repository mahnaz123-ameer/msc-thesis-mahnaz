import json
import pytest
from black.schema import get_schema


def test_get_schema_default():
    """Test retrieving the schema with the default tool name ('black')."""
    schema = get_schema()
    assert isinstance(schema, dict)
    assert len(schema) > 0


def test_get_schema_explicit_black():
    """Test retrieving the schema explicitly passing 'black' as tool_name."""
    schema = get_schema("black")
    assert isinstance(schema, dict)
    # Most JSON schemas have a '$schema' or 'properties' key
    assert any(key in schema for key in ("$schema", "properties", "type"))


def test_get_schema_invalid_tool_name():
    """Test that passing an unsupported tool name raises an AssertionError."""
    with pytest.raises(AssertionError) as exc_info:
        get_schema("flake8")
    assert "Only black is supported." in str(exc_info.value)

    with pytest.raises(AssertionError):
        get_schema("")
