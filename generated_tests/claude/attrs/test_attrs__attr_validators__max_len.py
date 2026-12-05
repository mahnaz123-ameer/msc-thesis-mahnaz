import pytest

import attr
from attr.validators import max_len


def make(n):
    @attr.s
    class C:
        x = attr.ib(validator=max_len(n))

    return C


def test_shorter_value_passes():
    C = make(3)
    assert C("ab").x == "ab"


def test_exact_length_passes():
    C = make(3)
    assert C("abc").x == "abc"


def test_longer_value_raises():
    C = make(3)
    with pytest.raises(ValueError):
        C("abcd")


def test_empty_value_passes():
    C = make(3)
    assert C("").x == ""
    assert C([]).x == []


def test_works_with_lists_tuples_dicts():
    C = make(2)
    assert C([1, 2]).x == [1, 2]
    assert C((1,)).x == (1,)
    assert C({"a": 1}).x == {"a": 1}
    with pytest.raises(ValueError):
        C([1, 2, 3])


def test_zero_length_only_allows_empty():
    C = make(0)
    assert C("").x == ""
    with pytest.raises(ValueError):
        C("a")


def test_error_message_contains_length():
    C = make(2)
    with pytest.raises(ValueError) as exc:
        C("abc")
    msg = str(exc.value)
    assert "2" in msg
    assert "3" in msg


def test_value_without_len_raises_type_error():
    C = make(2)
    with pytest.raises(TypeError):
        C(5)


def test_none_raises_type_error():
    C = make(2)
    with pytest.raises(TypeError):
        C(None)


def test_repr_contains_length():
    assert "5" in repr(max_len(5))


def test_equality():
    assert max_len(1) == max_len(1)
    assert max_len(1) != max_len(2)


def test_missing_argument_raises():
    with pytest.raises(TypeError):
        max_len()
