import pytest
from pydantic._internal._known_annotated_metadata import collect_known_metadata
from pydantic import Field, Strict


def test_collect_known_metadata_field_and_unknown():
    fi = Field(gt=1, max_length=10)
    known, remaining = collect_known_metadata([fi, "custom_meta", Ellipsis])
    assert known["gt"] == 1
    assert known["max_length"] == 10
    assert "custom_meta" in remaining
    assert Ellipsis in remaining


def test_collect_known_metadata_strict_class_and_instance():
    known1, rem1 = collect_known_metadata([Strict()])
    assert known1 == {"strict": True}
    assert rem1 == []

    known2, rem2 = collect_known_metadata([Strict])
    assert known2 == {"strict": True}
    assert rem2 == []


def test_collect_known_metadata_empty():
    assert collect_known_metadata([]) == ({}, [])
