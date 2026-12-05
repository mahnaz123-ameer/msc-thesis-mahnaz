import typing

import pytest
from pydantic import BaseModel, ValidationError, TypeAdapter
from pydantic.types import conint


def _adapter(**kwargs):
    return TypeAdapter(conint(**kwargs))


def test_no_constraints_accepts_int():
    ta = _adapter()
    assert ta.validate_python(5) == 5
    assert ta.validate_python(-5) == -5
    assert ta.validate_python(0) == 0


def test_returns_annotated_int():
    t = conint(gt=0)
    assert typing.get_origin(t) is typing.Annotated
    assert typing.get_args(t)[0] is int


def test_gt_constraint():
    ta = _adapter(gt=1)
    assert ta.validate_python(2) == 2
    with pytest.raises(ValidationError):
        ta.validate_python(1)
    with pytest.raises(ValidationError):
        ta.validate_python(0)


def test_ge_constraint():
    ta = _adapter(ge=1)
    assert ta.validate_python(1) == 1
    with pytest.raises(ValidationError):
        ta.validate_python(0)


def test_lt_constraint():
    ta = _adapter(lt=10)
    assert ta.validate_python(9) == 9
    with pytest.raises(ValidationError):
        ta.validate_python(10)


def test_le_constraint():
    ta = _adapter(le=10)
    assert ta.validate_python(10) == 10
    with pytest.raises(ValidationError):
        ta.validate_python(11)


def test_multiple_of_constraint():
    ta = _adapter(multiple_of=3)
    assert ta.validate_python(9) == 9
    assert ta.validate_python(0) == 0
    with pytest.raises(ValidationError):
        ta.validate_python(10)


def test_combined_range():
    ta = _adapter(ge=0, le=100)
    assert ta.validate_python(0) == 0
    assert ta.validate_python(100) == 100
    with pytest.raises(ValidationError):
        ta.validate_python(-1)
    with pytest.raises(ValidationError):
        ta.validate_python(101)


def test_lax_mode_coerces_string():
    ta = _adapter()
    assert ta.validate_python("42") == 42


def test_strict_mode_rejects_string():
    ta = _adapter(strict=True)
    with pytest.raises(ValidationError):
        ta.validate_python("42")
    assert ta.validate_python(42) == 42


def test_strict_mode_rejects_float():
    ta = _adapter(strict=True)
    with pytest.raises(ValidationError):
        ta.validate_python(3.0)


def test_lax_mode_accepts_integral_float():
    ta = _adapter()
    assert ta.validate_python(3.0) == 3


def test_rejects_fractional_float():
    ta = _adapter()
    with pytest.raises(ValidationError):
        ta.validate_python(3.5)


def test_rejects_non_numeric_string():
    ta = _adapter()
    with pytest.raises(ValidationError):
        ta.validate_python("abc")


def test_rejects_none():
    ta = _adapter()
    with pytest.raises(ValidationError):
        ta.validate_python(None)


def test_in_model_error_type():
    class Model(BaseModel):
        x: conint(gt=1)

    assert Model(x=2).x == 2
    with pytest.raises(ValidationError) as exc:
        Model(x=0)
    err = exc.value.errors()[0]
    assert err["type"] == "greater_than"
    assert err["loc"] == ("x",)
    assert err["ctx"] == {"gt": 1}


def test_in_model_multiple_of_error_type():
    class Model(BaseModel):
        x: conint(multiple_of=5)

    with pytest.raises(ValidationError) as exc:
        Model(x=7)
    assert exc.value.errors()[0]["type"] == "multiple_of"


def test_positional_arguments_not_allowed():
    with pytest.raises(TypeError):
        conint(True)


def test_large_integer():
    ta = _adapter(ge=0)
    big = 10**30
    assert ta.validate_python(big) == big
