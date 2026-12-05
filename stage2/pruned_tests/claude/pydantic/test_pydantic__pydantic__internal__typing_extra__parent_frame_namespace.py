import pytest

from pydantic._internal._typing_extra import parent_frame_namespace


def helper(**kwargs):
    return parent_frame_namespace(**kwargs)


def test_default_depth_returns_caller_locals():
    my_local = 123
    ns = helper()
    assert ns is not None
    assert ns['my_local'] == 123


def test_depth_one_returns_direct_caller_locals():
    marker = 'here'
    ns = parent_frame_namespace(parent_depth=1)
    assert ns['marker'] == 'here'


def test_nested_function_locals():
    def outer():
        Alias = int
        return helper(), Alias

    ns, alias = outer()
    assert ns['Alias'] is int


def test_force_returns_locals_from_function():
    value = 'v'
    ns = helper(force=True)
    assert ns['value'] == 'v'


def test_module_level_returns_none():
    g = {'helper': helper}
    exec('result = helper()', g)
    assert g['result'] is None


def test_module_level_with_force_returns_globals():
    g = {'helper': helper}
    exec('result = helper(force=True)', g)
    ns = g['result']
    assert ns is not None
    assert ns['helper'] is helper


def test_class_body_returns_class_namespace():
    class C:
        x = 10
        ns = parent_frame_namespace(parent_depth=1)

    assert C.ns['x'] == 10


def test_too_deep_raises_value_error():
    with pytest.raises(ValueError):
        parent_frame_namespace(parent_depth=100000)


def test_keyword_only_arguments():
    with pytest.raises(TypeError):
        parent_frame_namespace(2)


def test_invalid_depth_type():
    with pytest.raises(TypeError):
        parent_frame_namespace(parent_depth='2')
