import math
import pytest
from pydantic.types import confloat
from pydantic import BaseModel, ValidationError


def test_confloat_valid():
    class M(BaseModel):
        val: confloat(ge=0.0, lt=10.0, multiple_of=0.5)

    assert M(val=0.0).val == 0.0
    assert M(val=2.5).val == 2.5


def test_confloat_invalid_constraints_and_nan():
    class M(BaseModel):
        val: confloat(gt=0.0, le=5.0, strict=True, allow_inf_nan=False)

    with pytest.raises(ValidationError):
        M(val=0.0)
    with pytest.raises(ValidationError):
        M(val=5.1)
    with pytest.raises(ValidationError):
        M(val="1.5")
    with pytest.raises(ValidationError):
        M(val=math.nan)
