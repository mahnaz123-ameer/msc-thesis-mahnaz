from decimal import Decimal
import pytest
from pydantic.types import condecimal
from pydantic import BaseModel, ValidationError


def test_condecimal_valid():
    class M(BaseModel):
        val: condecimal(gt=Decimal("0"), le=Decimal("10.5"), max_digits=4, decimal_places=1)

    m = M(val=Decimal("10.5"))
    assert m.val == Decimal("10.5")


def test_condecimal_invalid_constraints():
    class M(BaseModel):
        val: condecimal(ge=Decimal("1"), lt=Decimal("5"), multiple_of=Decimal("0.5"), allow_inf_nan=False)

    with pytest.raises(ValidationError):
        M(val=Decimal("0.5"))
    with pytest.raises(ValidationError):
        M(val=Decimal("5.0"))
    with pytest.raises(ValidationError):
        M(val=Decimal("1.3"))
    with pytest.raises(ValidationError):
        M(val=Decimal("NaN"))
