import pytest
from pydantic._internal._fields import pydantic_general_metadata


def test_pydantic_general_metadata_basic():
    """Test creating metadata with standard keyword arguments."""
    meta_cls = pydantic_general_metadata(frozen=True, title="TestTitle")
    
    # Verify it returns a class instance (or object) representing the metadata
    assert meta_cls is not None
    # Depending on pydantic's internal implementation, check attributes if accessible
    assert getattr(meta_cls, "frozen", None) is True
    assert getattr(meta_cls, "title", None) == "TestTitle"


def test_pydantic_general_metadata_empty():
    """Test creating metadata with no arguments provided."""
    meta_cls = pydantic_general_metadata()
    assert meta_cls is not None


def test_pydantic_general_metadata_various_types():
    """Test creating metadata with different value types (int, str, list, dict, None)."""
    meta_cls = pydantic_general_metadata(
        strict=False,
        max_length=10,
        examples=["foo", "bar"],
        extra_info={"nested": True},
        description=None,
    )
    
    assert getattr(meta_cls, "strict", None) is False
    assert getattr(meta_cls, "max_length", None) == 10
    assert getattr(meta_cls, "examples", None) == ["foo", "bar"]
    assert getattr(meta_cls, "extra_info", None) == {"nested": True}
    assert getattr(meta_cls, "description", None) is None


def test_pydantic_general_metadata_caching_or_uniqueness():
    """Test calling the function multiple times with the same or different metadata."""
    meta1 = pydantic_general_metadata(gt=0)
    meta2 = pydantic_general_metadata(gt=0)
    meta3 = pydantic_general_metadata(gt=5)

    assert getattr(meta1, "gt", None) == 0
    assert getattr(meta2, "gt", None) == 0
    assert getattr(meta3, "gt", None) == 5
