import pytest

from pydantic.fields import PrivateAttr
from pydantic import BaseModel


def test_private_attr_default_value():
    class M(BaseModel):
        _secret: int = PrivateAttr(default=5)

    m = M()
    assert m._secret == 5


def test_private_attr_positional_default():
    class M(BaseModel):
        _secret: str = PrivateAttr('abc')

    assert M()._secret == 'abc'


def test_private_attr_default_factory():
    class M(BaseModel):
        _items: list = PrivateAttr(default_factory=list)

    a, b = M(), M()
    a._items.append(1)
    assert a._items == [1]
    assert b._items == []


def test_private_attr_not_in_fields_or_dump():
    class M(BaseModel):
        x: int = 1
        _p: int = PrivateAttr(default=2)

    m = M()
    assert '_p' not in M.model_fields
    assert m.model_dump() == {'x': 1}
    assert '_p' in M.__private_attributes__


def test_private_attr_not_settable_through_init():
    class M(BaseModel):
        _p: int = PrivateAttr(default=2)

    m = M(_p=10)
    assert m._p == 2


def test_private_attr_can_be_assigned():
    class M(BaseModel):
        _p: int = PrivateAttr(default=0)

    m = M()
    m._p = 99
    assert m._p == 99


def test_private_attr_no_validation_on_assignment():
    class M(BaseModel):
        _p: int = PrivateAttr(default=0)

    m = M()
    m._p = 'not an int'
    assert m._p == 'not an int'


def test_private_attr_without_default_raises_attribute_error_on_access():
    class M(BaseModel):
        _p: int = PrivateAttr()

    m = M()
    with pytest.raises(AttributeError):
        _ = m._p


def test_private_attr_returns_model_private_attr_object():
    attr = PrivateAttr(default=1)
    assert type(attr).__name__ == 'ModelPrivateAttr'
    assert attr.default == 1


def test_private_attr_get_default():
    attr = PrivateAttr(default_factory=lambda: {'a': 1})
    assert attr.get_default() == {'a': 1}
    attr2 = PrivateAttr(default=3)
    assert attr2.get_default() == 3


def test_default_and_default_factory_both_raise():
    with pytest.raises(TypeError):
        PrivateAttr(default=1, default_factory=lambda: 2)


def test_mutable_default_is_copied_per_instance():
    class M(BaseModel):
        _d: dict = PrivateAttr(default={})

    a, b = M(), M()
    a._d['k'] = 1
    assert b._d == {}


def test_private_attr_on_non_underscore_name_raises():
    with pytest.raises(NameError):

        class M(BaseModel):
            public: int = PrivateAttr(default=1)


def test_private_attr_not_affecting_equality_fields():
    class M(BaseModel):
        x: int
        _p: int = PrivateAttr(default=0)

    assert M(x=1).model_dump_json() == '{"x":1}'


def test_init_keyword_only():
    with pytest.raises(TypeError):
        PrivateAttr(1, None)
