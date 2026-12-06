import math
import typing

import pytest

from pydantic.types import confloat
from pydantic import BaseModel, TypeAdapter, ValidationError


def test_returns_annotated_float():
    t = confloat()
    assert typing.get_origin(t) is typing.Annotated
    assert typing.get_args(t)[0] is float


def test_no_constraints():
    ta = TypeAdapter(confloat())
    assert ta.validate_python(1.5) == 1.5
    assert ta.validate_python(2) == 2.0
    assert ta.validate_python('3.5') == 3.5


def test_gt():
    ta = TypeAdapter(confloat(gt=1.0))
    assert ta.validate_python(1.1) == 1.1
    with pytest.raises(ValidationError) as exc_info:
        ta.validate_python(1.0)
    assert exc_info.value.errors()[0]['type'] == 'greater_than'


def test_ge():
    ta = TypeAdapter(confloat(ge=0))
    assert ta.validate_python(0.0) == 0.0
    with pytest.raises(ValidationError) as exc_info:
        ta.validate_python(-0.001)
    assert exc_info.value.errors()[0]['type'] == 'greater_than_equal'


def test_lt():
    ta = TypeAdapter(confloat(lt=5))
    assert ta.validate_python(4.999) == 4.999
    with pytest.raises(ValidationError) as exc_info:
        ta.validate_python(5)
    assert exc_info.value.errors()[0]['type'] == 'less_than'


def test_le():
    ta = TypeAdapter(confloat(le=5))
    assert ta.validate_python(5.0) == 5.0
    with pytest.raises(ValidationError) as exc_info:
        ta.validate_python(5.1)
    assert exc_info.value.errors()[0]['type'] == 'less_than_equal'


def test_range():
    ta = TypeAdapter(confloat(ge=0, le=1))
    assert ta.validate_python(0.5) == 0.5
    with pytest.raises(ValidationError):
        ta.validate_python(1.5)
    with pytest.raises(ValidationError):
        ta.validate_python(-0.5)


def test_multiple_of():
    ta = TypeAdapter(confloat(multiple_of=0.5))
    assert ta.validate_python(2.5) == 2.5
    with pytest.raises(ValidationError) as exc_info:
        ta.validate_python(2.3)
    assert exc_info.value.errors()[0]['type'] == 'multiple_of'


def test_inf_nan_allowed_by_default():
    ta = TypeAdapter(confloat())
    assert ta.validate_python(float('inf')) == float('inf')
    assert math.isnan(ta.validate_python(float('nan')))


def test_allow_inf_nan_false():
    ta = TypeAdapter(confloat(allow_inf_nan=False))
    with pytest.raises(ValidationError) as exc_info:
        ta.validate_python(float('inf'))
    assert exc_info.value.errors()[0]['type'] == 'finite_number'
    with pytest.raises(ValidationError):
        ta.validate_python(float('nan'))
    assert ta.validate_python(1.0) == 1.0


def test_strict_rejects_string():
    ta = TypeAdapter(confloat(strict=True))
    with pytest.raises(ValidationError):
        ta.validate_python('1.5')
    assert ta.validate_python(1.5) == 1.5


def test_strict_accepts_int():
    ta = TypeAdapter(confloat(strict=True))
    assert ta.validate_python(1) == 1.0


def test_invalid_values():
    ta = TypeAdapter(confloat())
    with pytest.raises(ValidationError):
        ta.validate_python('abc')
    with pytest.raises(ValidationError):
        ta.validate_python(None)
    with pytest.raises(ValidationError):
        ta.validate_python([1.0])


def test_docstring_example():
    class ConstrainedExample(BaseModel):
        constrained_float: confloat(gt=1.0)

    assert ConstrainedExample(constrained_float=1.1).constrained_float == 1.1
    with pytest.raises(ValidationError) as exc_info:
        ConstrainedExample(constrained_float=0.9)
    err = exc_info.value.errors()[0]
    assert err['type'] == 'greater_than'
    assert err['ctx'] == {'gt': 1.0}
    assert err['input'] == 0.9


def test_metadata_none_when_not_set():
    args = typing.get_args(confloat())
    assert args[1] is None
    assert args[3] is None
    assert args[4] is None


def test_keyword_only():
    with pytest.raises(TypeError):
        confloat(1.0)


def test_json_schema():
    schema = TypeAdapter(confloat(gt=0, le=10)).json_schema()
    assert schema['type'] == 'number'
    assert schema['exclusiveMinimum'] == 0
    assert schema['maximum'] == 10
