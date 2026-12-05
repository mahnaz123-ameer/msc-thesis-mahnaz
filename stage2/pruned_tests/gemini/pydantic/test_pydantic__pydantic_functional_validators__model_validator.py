import pytest
from pydantic.functional_validators import model_validator
from pydantic import BaseModel, ValidationError


def test_model_validator_after_and_before():
    class Rect(BaseModel):
        w: int
        h: int

        @model_validator(mode="before")
        @classmethod
        def coerce_list(cls, data):
            if isinstance(data, list):
                return {"w": data[0], "h": data[1]}
            return data

        @model_validator(mode="after")
        def check_positive(self):
            if self.w <= 0 or self.h <= 0:
                raise ValueError("dimensions must be positive")
            return self

    r = Rect.model_validate([3, 4])
    assert (r.w, r.h) == (3, 4)

    with pytest.raises(ValidationError):
        Rect(w=-1, h=4)


def test_model_validator_wrap():
    class M(BaseModel):
        x: int

        @model_validator(mode="wrap")
        @classmethod
        def wrap_val(cls, data, handler):
            inst = handler(data)
            inst.x += 1
            return inst

    assert M(x=5).x == 6
