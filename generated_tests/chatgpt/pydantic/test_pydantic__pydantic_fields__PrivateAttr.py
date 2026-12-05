from pydantic import BaseModel
from pydantic.fields import PrivateAttr

def test_private_attr_default_value():
    class M(BaseModel): _x=PrivateAttr(default=3)
    assert M()._x == 3
def test_private_attr_default_factory():
    class M(BaseModel): _items=PrivateAttr(default_factory=list)
    assert M()._items == []
def test_private_factory_is_per_instance():
    class M(BaseModel): _items=PrivateAttr(default_factory=list)
    a,b=M(),M(); a._items.append(1); assert b._items == []
def test_private_attr_can_be_mutated():
    class M(BaseModel): _x=PrivateAttr(default=1)
    m=M(); m._x=8; assert m._x == 8
def test_private_attr_excluded_from_dump():
    class M(BaseModel): x:int=1; _secret=PrivateAttr(default="s")
    assert M().model_dump() == {"x":1}
def test_private_attr_does_not_change_fields():
    class M(BaseModel): x:int; _y=PrivateAttr(default=2)
    assert "_y" not in M.model_fields
def test_private_attr_accepts_none_default():
    class M(BaseModel): _x=PrivateAttr(default=None)
    assert M()._x is None
def test_private_attr_accepts_scalar_default():
    class M(BaseModel): _x=PrivateAttr(default="ok")
    assert M()._x == "ok"
def test_private_attr_model_validation_works():
    class M(BaseModel): x:int; _cache=PrivateAttr(default=0)
    assert M(x="4").x == 4
def test_private_attr_values_are_independent():
    class M(BaseModel): _x=PrivateAttr(default_factory=dict)
    assert M()._x is not M()._x
