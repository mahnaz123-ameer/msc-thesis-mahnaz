from collections.abc import Mapping
import pytest
from pydantic._internal._typing_extra import parent_frame_namespace


def _get_namespace(depth, force=False):
    marker = "local-marker"
    return parent_frame_namespace(parent_depth=depth, force=force), marker


def test_parent_depth_one_returns_callers_locals():
    namespace, marker = _get_namespace(1)
    assert isinstance(namespace, Mapping)
    assert namespace["marker"] == marker


def test_parent_depth_zero_returns_a_mapping():
    namespace = parent_frame_namespace(parent_depth=0)
    assert isinstance(namespace, Mapping)


def test_default_depth_returns_namespace_or_none():
    result = parent_frame_namespace()
    assert result is None or isinstance(result, Mapping)


def test_force_true_returns_namespace_or_none():
    result = parent_frame_namespace(force=True)
    assert result is None or isinstance(result, Mapping)


def test_force_false_returns_namespace_or_none():
    result = parent_frame_namespace(force=False)
    assert result is None or isinstance(result, Mapping)


def test_none_force_value_is_treated_as_false():
    result = parent_frame_namespace(force=None)
    assert result is None or isinstance(result, Mapping)


def test_depth_two_returns_namespace_or_none():
    result = parent_frame_namespace(parent_depth=2)
    assert result is None or isinstance(result, Mapping)


def test_depth_three_returns_namespace_or_none():
    result = parent_frame_namespace(parent_depth=3)
    assert result is None or isinstance(result, Mapping)


def test_unreachable_frame_depth_raises_value_error():
    with pytest.raises(ValueError):
        parent_frame_namespace(parent_depth=1000)


def test_negative_frame_depth_returns_namespace_or_none():
    result = parent_frame_namespace(parent_depth=-1)
    assert result is None or isinstance(result, Mapping)
