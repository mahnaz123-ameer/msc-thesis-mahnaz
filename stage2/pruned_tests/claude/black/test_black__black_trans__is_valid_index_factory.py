import pytest

from black.trans import is_valid_index_factory


def test_docstring_example():
    is_valid_index = is_valid_index_factory([1, 2, 3])
    assert is_valid_index(0)
    assert is_valid_index(2)
    assert not is_valid_index(3)
    assert not is_valid_index(-1)


def test_returns_callable():
    assert callable(is_valid_index_factory([]))


def test_empty_sequence_no_valid_index():
    f = is_valid_index_factory([])
    assert f(0) is False
    assert f(-1) is False


def test_single_element():
    f = is_valid_index_factory(["a"])
    assert f(0) is True
    assert f(1) is False


def test_string_sequence():
    f = is_valid_index_factory("abc")
    assert f(2) is True
    assert f(3) is False


def test_tuple_and_range():
    assert is_valid_index_factory((1, 2))(1) is True
    assert is_valid_index_factory(range(5))(4) is True
    assert is_valid_index_factory(range(5))(5) is False


def test_large_negative_and_positive():
    f = is_valid_index_factory([1, 2, 3])
    assert f(-100) is False
    assert f(100) is False


def test_reflects_sequence_mutation():
    data = [1]
    f = is_valid_index_factory(data)
    assert f(1) is False
    data.append(2)
    assert f(1) is True


def test_returns_bool():
    assert isinstance(is_valid_index_factory([1])(0), bool)


def test_non_int_index_raises():
    f = is_valid_index_factory([1, 2])
    with pytest.raises(TypeError):
        f("0")


def test_sequence_without_len_raises_on_call():
    f = is_valid_index_factory(5)
    with pytest.raises(TypeError):
        f(0)
