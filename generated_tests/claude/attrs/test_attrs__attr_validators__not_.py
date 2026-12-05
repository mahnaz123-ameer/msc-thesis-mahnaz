import pytest

import attr
from attr.validators import in_, instance_of, not_


def make(v):
    @attr.s
    class C:
        x = attr.ib(validator=v)

    return C


def test_inverts_in_validator_allows_value_outside():
    C = make(not_(in_([1, 2])))
    assert C(3).x == 3


def test_inverts_in_validator_rejects_value_inside():
    C = make(not_(in_([1, 2])))
    with pytest.raises(ValueError):
        C(1)


def test_inverts_instance_of_type_error_suppressed():
    C = make(not_(instance_of(str)))
    assert C(1).x == 1
    with pytest.raises(ValueError):
        C("s")


def test_error_args_contain_details():
    inner = in_([1, 2])
    C = make(not_(inner))
    with pytest.raises(ValueError) as exc:
        C(1)
    args = exc.value.args
    assert args[1].name == "x"
    assert args[2] is inner
    assert args[3] == 1
    assert args[4] == (ValueError, TypeError)


def test_custom_msg_used():
    C = make(not_(in_([1]), msg="custom message"))
    with pytest.raises(ValueError) as exc:
        C(1)
    assert exc.value.args[0] == "custom message"


def test_single_exc_type_not_tuple_is_wrapped():
    v = not_(in_([1]), exc_types=ValueError)
    assert v.exc_types == (ValueError,)


def test_exc_types_list_converted_to_tuple():
    v = not_(in_([1]), exc_types=[ValueError, KeyError])
    assert v.exc_types == (ValueError, KeyError)


def test_default_exc_types():
    v = not_(in_([1]))
    assert v.exc_types == (ValueError, TypeError)


def test_uncaptured_exception_passes_through():
    def raises_key_error(inst, a, v):
        raise KeyError("k")

    C = make(not_(raises_key_error))
    with pytest.raises(KeyError):
        C(1)


def test_restricted_exc_types_lets_type_error_through():
    C = make(not_(instance_of(str), exc_types=ValueError))
    with pytest.raises(TypeError):
        C(1)


def test_double_negation():
    C = make(not_(not_(in_([1, 2]))))
    assert C(1).x == 1
    with pytest.raises(ValueError):
        C(3)


def test_exc_types_must_be_keyword():
    with pytest.raises(TypeError):
        not_(in_([1]), "msg")


def test_missing_validator_raises():
    with pytest.raises(TypeError):
        not_()
