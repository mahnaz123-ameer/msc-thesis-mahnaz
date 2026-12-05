from pydantic._internal._type_refs import any_type_ref


def test_none_has_fallback_reference():
    result = any_type_ref(None)
    assert result.startswith("<No __module__>.<No __qualname__: None>:")


def test_empty_string_has_fallback_reference():
    result = any_type_ref("")
    assert result.startswith("<No __module__>.<No __qualname__: >:")


def test_integer_value_has_fallback_reference():
    result = any_type_ref(0)
    assert result.startswith("<No __module__>.<No __qualname__: 0>:")


def test_builtin_type_uses_qualified_name():
    assert any_type_ref(int).startswith("builtins.int:")


def test_string_type_uses_qualified_name():
    assert any_type_ref(str).startswith("builtins.str:")


def test_list_type_uses_qualified_name():
    assert any_type_ref(list).startswith("builtins.list:")


def test_origin_overrides_none_type():
    assert any_type_ref(None, origin=int).startswith("builtins.int:")


def test_explicit_origin_is_used():
    assert any_type_ref(str, origin=list).startswith("builtins.list:")


def test_none_type_class_has_builtin_reference():
    assert any_type_ref(type(None)).startswith("builtins.NoneType:")


def test_reference_is_nonempty_for_unusual_object():
    result = any_type_ref(object())
    assert isinstance(result, str) and ":" in result
