from attr._compat import get_generic_base

import typing


def test_typing_list_returns_origin():
    assert get_generic_base(typing.List[int]) is list


def test_typing_dict_returns_origin():
    assert get_generic_base(typing.Dict[str, int]) is dict


def test_typing_set_returns_origin():
    assert get_generic_base(typing.Set[str]) is set


def test_typing_tuple_returns_origin():
    assert get_generic_base(typing.Tuple[int, str]) is tuple


def test_user_defined_generic_returns_origin():
    T = typing.TypeVar("T")

    class MyGeneric(typing.Generic[T]):
        pass

    assert get_generic_base(MyGeneric[int]) is MyGeneric


def test_plain_class_returns_none():
    class Plain:
        pass

    assert get_generic_base(Plain) is None


def test_builtin_type_returns_none():
    assert get_generic_base(int) is None


def test_plain_instance_returns_none():
    assert get_generic_base(42) is None


def test_none_input_returns_none():
    assert get_generic_base(None) is None


def test_string_input_returns_none():
    assert get_generic_base("not a class") is None


def test_builtin_generic_alias_returns_none():
    # list[int] is a types.GenericAlias in modern Python, not typing._GenericAlias.
    # This function only recognizes typing._GenericAlias.
    assert get_generic_base(list[int]) is None


def test_unparameterized_user_generic_returns_none():
    T = typing.TypeVar("T")

    class MyGeneric(typing.Generic[T]):
        pass

    assert get_generic_base(MyGeneric) is None


def test_function_input_returns_none():
    def f():
        pass

    assert get_generic_base(f) is None


def test_object_instance_returns_none():
    assert get_generic_base(object()) is None
