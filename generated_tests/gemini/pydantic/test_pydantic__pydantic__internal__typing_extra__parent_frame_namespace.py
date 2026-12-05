from collections.abc import MutableMapping
import pytest
from pydantic._internal._typing_extra import parent_frame_namespace


def test_parent_frame_namespace_inside_function():
    local_var = 123
    ns = parent_frame_namespace(parent_depth=1)
    assert ns is not None
    assert ns["local_var"] == 123


def test_parent_frame_namespace_default_depth():
    def inner():
        inner_val = 456
        return parent_frame_namespace(parent_depth=2)

    outer_val = 789
    ns = inner()
    assert ns is not None
    assert ns["outer_val"] == 789


def test_parent_frame_namespace_force_true():
    local_marker = "ok"
    ns = parent_frame_namespace(parent_depth=1, force=True)
    assert ns is not None
    assert ns["local_marker"] == "ok"


def test_parent_frame_namespace_invalid_depth():
    with pytest.raises(ValueError):
        parent_frame_namespace(parent_depth=10000)
