import pytest

from fastapi._compat.v2 import normalize_name


def test_valid_name_unchanged():
    assert normalize_name("Body_create_item") == "Body_create_item"


def test_allowed_special_characters_kept():
    assert normalize_name("a.b-c_d") == "a.b-c_d"


def test_digits_kept():
    assert normalize_name("Model123") == "Model123"


def test_spaces_replaced():
    assert normalize_name("my model") == "my_model"


def test_brackets_replaced():
    assert normalize_name("List[int]") == "List_int_"


def test_generic_model_name():
    assert normalize_name("Page[Item, str]") == "Page_Item__str_"


def test_slash_and_colon_replaced():
    assert normalize_name("a/b:c") == "a_b_c"


def test_each_char_replaced_individually():
    assert normalize_name("a!!b") == "a__b"


def test_unicode_replaced():
    assert normalize_name("café") == "caf_"


def test_empty_string():
    assert normalize_name("") == ""


def test_only_invalid_characters():
    assert normalize_name("@#$") == "___"


def test_length_preserved():
    name = "x[y] z!"
    assert len(normalize_name(name)) == len(name)


def test_idempotent():
    once = normalize_name("Foo[Bar] baz")
    assert normalize_name(once) == once


def test_newline_replaced():
    assert normalize_name("a\nb") == "a_b"


def test_none_raises_type_error():
    with pytest.raises(TypeError):
        normalize_name(None)


def test_int_raises_type_error():
    with pytest.raises(TypeError):
        normalize_name(123)
