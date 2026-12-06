import pytest

from fastapi._compat.v2 import normalize_name








def test_spaces_replaced():
    assert normalize_name("my model") == "my_model"
















def test_length_preserved():
    name = "x[y] z!"
    assert len(normalize_name(name)) == len(name)


def test_idempotent():
    once = normalize_name("Foo[Bar] baz")
    assert normalize_name(once) == once




def test_none_raises_type_error():
    with pytest.raises(TypeError):
        normalize_name(None)


def test_int_raises_type_error():
    with pytest.raises(TypeError):
        normalize_name(123)
