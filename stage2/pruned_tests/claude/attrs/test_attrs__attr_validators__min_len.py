import pytest

import attr
from attr.validators import min_len


def make(n):
    @attr.s
    class C:
        x = attr.ib(validator=min_len(n))

    return C


def test_longer_value_passes():
    C = make(2)
    assert C("abc").x == "abc"


def test_exact_length_passes():
    C = make(2)
    assert C("ab").x == "ab"


def test_shorter_value_raises():
    C = make(2)
    with pytest.raises(ValueError):
        C("a")


def test_empty_value_raises_with_positive_min():
    C = make(1)
    with pytest.raises(ValueError):
        C("")
    with pytest.raises(ValueError):
        C([])


def test_zero_min_allows_empty():
    C = make(0)
    assert C("").x == ""


def test_works_with_lists_tuples_dicts():
    C = make(2)
    assert C([1, 2]).x == [1, 2]
    assert C((1, 2, 3)).x == (1, 2, 3)
    with pytest.raises(ValueError):
        C({"a": 1})


def test_error_message_contains_lengths():
    C = make(3)
    with pytest.raises(ValueError) as exc:
        C("a")
    msg = str(exc.value)
    assert "3" in msg
    assert "1" in msg


def test_value_without_len_raises_type_error():
    C = make(2)
    with pytest.raises(TypeError):
        C(5)


def test_none_raises_type_error():
    C = make(2)
    with pytest.raises(TypeError):
        C(None)


def test_repr_contains_length():
    assert "4" in repr(min_len(4))


def test_equality():
    assert min_len(1) == min_len(1)
    assert min_len(1) != min_len(2)


def test_missing_argument_raises():
    with pytest.raises(TypeError):
        min_len()
