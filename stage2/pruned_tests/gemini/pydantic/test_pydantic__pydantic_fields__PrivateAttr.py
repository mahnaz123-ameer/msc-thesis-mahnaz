import pytest
from pydantic.fields import PrivateAttr
from pydantic import BaseModel


def test_private_attr_default_and_factory():
    class M(BaseModel):
        _x: int = PrivateAttr(default=10)
        _items: list[int] = PrivateAttr(default_factory=list)

    m1 = M()
    m2 = M()
    assert m1._x == 10
    m1._items.append(1)
    assert m2._items == []


def test_private_attr_factory_with_data():
    class M(BaseModel):
        name: str
        _upper: str = PrivateAttr(default_factory=lambda data: data["name"].upper())

    m = M(name="alice")
    assert m._upper == "ALICE"


def test_private_attr_both_default_and_factory_raises():
    with pytest.raises(TypeError, match="cannot specify both default and default_factory"):
        PrivateAttr(default=1, default_factory=list)
