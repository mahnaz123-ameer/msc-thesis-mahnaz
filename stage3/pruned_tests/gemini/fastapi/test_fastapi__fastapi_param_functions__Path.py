import pytest
from fastapi.param_functions import Path


def test_path_default():
    """Test Path function returns an instance representing a path parameter."""
    param = Path()
    assert param is not None


def test_path_with_numeric_validations():
    """Test Path function with numeric validation constraints (gt, ge, lt, le)."""
    param = Path(gt=0, ge=1, lt=10, le=9)
    assert param.gt == 0
    assert param.ge == 1
    assert param.lt == 10
    assert param.le == 9


def test_path_with_string_validations():
    """Test Path function with string length and pattern constraints."""
    param = Path(min_length=2, max_length=5, pattern="^[a-z]+$")
    assert param.min_length == 2
    assert param.max_length == 5
    assert param.pattern == "^[a-z]+$"


def test_path_with_metadata():
    """Test Path function with title, description, and examples."""
    param = Path(
        title="Item ID",
        description="The ID of the item",
        examples=[1, 2, 3],
        deprecated=True,
    )
    assert param.title == "Item ID"
    assert param.description == "The ID of the item"
    assert param.examples == [1, 2, 3]
    assert param.deprecated is True


def test_path_with_alias_and_schema():
    """Test Path function with alias and include_in_schema settings."""
    param = Path(alias="item-id", include_in_schema=False)
    assert param.alias == "item-id"
    assert param.include_in_schema is False
