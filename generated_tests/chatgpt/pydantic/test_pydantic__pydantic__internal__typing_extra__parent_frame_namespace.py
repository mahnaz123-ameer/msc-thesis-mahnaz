from pydantic._internal._typing_extra import parent_frame_namespace
import json
import pytest


def test_parent_frame_namespace_01_normal_example():
    with pytest.raises(ValueError):
        parent_frame_namespace()

def test_parent_frame_namespace_02_example_parent_depth():
    with pytest.raises(ValueError):
        parent_frame_namespace(parent_depth=2)

def test_parent_frame_namespace_03_zero_parent_depth():
    result = parent_frame_namespace(parent_depth=0)
    assert type(result).__name__ == 'FrameLocalsProxy'

def test_parent_frame_namespace_04_parent_depth():
    with pytest.raises(ValueError):
        parent_frame_namespace(parent_depth=10)

def test_parent_frame_namespace_05_parent_depth():
    with pytest.raises(ValueError):
        parent_frame_namespace(parent_depth=100)

def test_parent_frame_namespace_06_negative_parent_depth():
    result = parent_frame_namespace(parent_depth=-1)
    assert type(result).__name__ == 'FrameLocalsProxy'

def test_parent_frame_namespace_07_from_the_library_s_tests_force():
    with pytest.raises(ValueError):
        parent_frame_namespace(force=True)

def test_parent_frame_namespace_08_none_input_force():
    with pytest.raises(ValueError):
        parent_frame_namespace(force=None)

def test_parent_frame_namespace_09_combined_boundary_inputs():
    with pytest.raises(ValueError):
        parent_frame_namespace(parent_depth=2, force=None)

def test_parent_frame_namespace_10_combined_boundary_inputs():
    result = parent_frame_namespace(parent_depth=0, force=None)
    assert type(result).__name__ == 'FrameLocalsProxy'
