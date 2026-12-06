import pytest
from pydantic.dataclasses import dataclass
from pydantic import ValidationError
def test_dataclass_constructs():
    @dataclass
    class D: x:int
    assert D(1).x == 1
def test_dataclass_coerces_integer():
    @dataclass
    class D: x:int
    assert D("2").x == 2
def test_dataclass_rejects_invalid_integer():
    @dataclass
    class D: x:int
    with pytest.raises(ValidationError): D("bad")
def test_dataclass_default_value():
    @dataclass
    class D: x:int=4
    assert D().x == 4
def test_dataclass_repr_contains_fields():
    @dataclass
    class D: x:int
    assert "x=3" in repr(D(3))
def test_dataclass_equality():
    @dataclass
    class D: x:int
    assert D(1)==D(1)
def test_dataclass_inequality():
    @dataclass
    class D: x:int
    assert D(1)!=D(2)
def test_dataclass_multiple_fields():
    @dataclass
    class D: x:int; y:str
    d=D("5","6"); assert (d.x,d.y)==(5,"6")
def test_dataclass_is_standard_dataclass():
    import dataclasses
    @dataclass
    class D: x:int
    assert dataclasses.is_dataclass(D)
def test_dataclass_post_init_sees_validated_data():
    @dataclass
    class D:
        x:int
        def __post_init__(self): self.x += 1
    assert D("4").x==5
