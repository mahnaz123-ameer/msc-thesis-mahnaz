import pytest
from pydantic.types import conint
from pydantic import BaseModel, ValidationError


def test_conint_valid():
    class M(BaseModel):
        val: conint(ge=2, lt=10, multiple_of=2)

    assert M(val=2).val == 2
    assert M(val=8).val == 8


def test_conint_invalid_constraints_and_strict():
    class M(BaseModel):
        val: conint(gt=0, le=10, strict=True, multiple_of=3)

    with pytest.raises(ValidationError):
        M(val=0)
    with pytest.raises(ValidationError):
        M(val=12)
    with pytest.raises(ValidationError):
        M(val=4)
    with pytest.raises(ValidationError):
        M(val="3")
