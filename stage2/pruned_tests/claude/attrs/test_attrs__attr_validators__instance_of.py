import pytest

import attr
from attr.validators import instance_of


def make(t):
    @attr.s
    class C:
        x = attr.ib(validator=instance_of(t))

    return C


def test_correct_type_passes():
    C = make(int)
    assert C(5).x == 5


def test_wrong_type_raises_type_error():
    C = make(int)
    with pytest.raises(TypeError):
        C("5")


def test_error_args_contain_details():
    C = make(int)
    with pytest.raises(TypeError) as exc:
        C("5")
    msg, attribute, expected, value = exc.value.args
    assert "'x' must be" in msg
    assert attribute.name == "x"
    assert expected is int
    assert value == "5"


def test_subclass_instance_passes():
    C = make(int)
    assert C(True).x is True


def test_tuple_of_types():
    C = make((int, str))
    assert C(1).x == 1
    assert C("a").x == "a"
    with pytest.raises(TypeError):
        C(1.0)


def test_object_type_accepts_anything():
    C = make(object)
    assert C(None).x is None


def test_none_value_rejected_for_int():
    C = make(int)
    with pytest.raises(TypeError):
        C(None)


def test_user_defined_class():
    class Foo:
        pass

    class Bar(Foo):
        pass

    C = make(Foo)
    assert isinstance(C(Bar()).x, Bar)
    with pytest.raises(TypeError):
        C(object())


def test_empty_tuple_rejects_everything():
    C = make(())
    with pytest.raises(TypeError):
        C(1)


def test_repr_mentions_type():
    assert "int" in repr(instance_of(int))


def test_validator_equality():
    assert instance_of(int) == instance_of(int)
    assert instance_of(int) != instance_of(str)


def test_invalid_type_argument_raises_on_validation():
    C = make("not a type")
    with pytest.raises(TypeError):
        C(1)


def test_missing_argument_raises():
    with pytest.raises(TypeError):
        instance_of()
