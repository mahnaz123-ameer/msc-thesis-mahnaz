import pytest

from black.schema import get_schema


def test_default_returns_dict():
    schema = get_schema()
    assert isinstance(schema, dict)


def test_explicit_black_tool_name():
    assert get_schema("black") == get_schema()


def test_schema_has_properties():
    schema = get_schema()
    assert "properties" in schema
    assert isinstance(schema["properties"], dict)


def test_schema_contains_known_options():
    props = get_schema()["properties"]
    assert "line-length" in props
    assert "target-version" in props


def test_schema_returns_fresh_object():
    a = get_schema()
    a["mutated"] = True
    b = get_schema()
    assert "mutated" not in b


def test_other_tool_name_raises_assertion_error():
    with pytest.raises(AssertionError, match="Only black is supported"):
        get_schema("isort")


def test_empty_tool_name_raises():
    with pytest.raises(AssertionError):
        get_schema("")


def test_case_sensitive_tool_name():
    with pytest.raises(AssertionError):
        get_schema("Black")


def test_none_tool_name_raises():
    with pytest.raises(AssertionError):
        get_schema(None)
