import pytest
from pydantic._internal._known_annotated_metadata import expand_grouped_metadata
from pydantic import Field


def test_expand_grouped_metadata_plain_items():
    assert list(expand_grouped_metadata([1, "a", int])) == [1, "a", int]
    assert list(expand_grouped_metadata([])) == []


def test_expand_grouped_metadata_field_info():
    fi = Field(gt=0, description="pos")
    expanded = list(expand_grouped_metadata([fi]))
    assert len(expanded) >= 2
    # Original FieldInfo metadata should remain intact
    assert len(fi.metadata) >= 1


def test_expand_grouped_metadata_invalid_non_iterable():
    with pytest.raises(TypeError):
        list(expand_grouped_metadata(123))
