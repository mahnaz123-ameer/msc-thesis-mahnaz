import pytest
from pydantic.fields import computed_field
from pydantic import BaseModel


def test_computed_field_basic_and_alias():
    class Rect(BaseModel):
        w: int
        h: int

        @computed_field(alias="totalArea")
        @property
        def area(self) -> int:
            return self.w * self.h

    r = Rect(w=3, h=4)
    assert r.area == 12
    assert r.model_dump() == {"w": 3, "h": 4, "area": 12}
    assert r.model_dump(by_alias=True) == {"w": 3, "h": 4, "totalArea": 12}


def test_computed_field_without_parens():
    class M(BaseModel):
        x: int

        @computed_field
        def doubled(self) -> int:
            return self.x * 2

    m = M(x=5)
    assert m.doubled == 10
    assert m.model_dump() == {"x": 5, "doubled": 10}
