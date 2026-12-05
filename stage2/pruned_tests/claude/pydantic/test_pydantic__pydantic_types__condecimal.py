import typing
from decimal import Decimal

import pytest

from pydantic.types import condecimal
from pydantic import BaseModel, TypeAdapter, ValidationError


def test_returns_annotated_decimal():
    t = condecimal()
    assert typing.get_origin(t) is typing.Annotated
    assert typing.get_args(t)[0] is Decimal


def test_no_constraints():
    ta = TypeAdapter(condecimal())
    assert ta.validate_python(Decimal('1.5')) == Decimal('1.5')
    assert ta.validate_python('2.25') == Decimal('2.25')
    assert ta.validate_python(3) == Decimal(3)


def test_gt():
    ta = TypeAdapter(condecimal(gt=Decimal('1.0')))
    assert ta.validate_python(Decimal('1.1')) == Decimal('1.1')
    with pytest.raises(ValidationError) as exc_info:
        ta.validate_python(Decimal('1.0'))
    assert exc_info.value.errors()[0]['type'] == 'greater_than'


def test_ge():
    ta = TypeAdapter(condecimal(ge=0))
    assert ta.validate_python(Decimal('0')) == Decimal('0')
    with pytest.raises(ValidationError):
        ta.validate_python(Decimal('-0.01'))


def test_lt():
    ta = TypeAdapter(condecimal(lt=10))
    assert ta.validate_python(Decimal('9.99')) == Decimal('9.99')
    with pytest.raises(ValidationError) as exc_info:
        ta.validate_python(Decimal('10'))
    assert exc_info.value.errors()[0]['type'] == 'less_than'


def test_le():
    ta = TypeAdapter(condecimal(le=Decimal('5')))
    assert ta.validate_python(Decimal('5')) == Decimal('5')
    with pytest.raises(ValidationError):
        ta.validate_python(Decimal('5.0001'))


def test_multiple_of():
    ta = TypeAdapter(condecimal(multiple_of=Decimal('0.25')))
    assert ta.validate_python(Decimal('0.75')) == Decimal('0.75')
    with pytest.raises(ValidationError) as exc_info:
        ta.validate_python(Decimal('0.3'))
    assert exc_info.value.errors()[0]['type'] == 'multiple_of'


def test_max_digits():
    ta = TypeAdapter(condecimal(max_digits=4))
    assert ta.validate_python(Decimal('12.34')) == Decimal('12.34')
    with pytest.raises(ValidationError):
        ta.validate_python(Decimal('123.45'))


def test_decimal_places():
    ta = TypeAdapter(condecimal(decimal_places=2))
    assert ta.validate_python(Decimal('1.23')) == Decimal('1.23')
    with pytest.raises(ValidationError):
        ta.validate_python(Decimal('1.234'))


def test_max_digits_and_decimal_places():
    ta = TypeAdapter(condecimal(max_digits=5, decimal_places=2))
    assert ta.validate_python(Decimal('123.45')) == Decimal('123.45')
    with pytest.raises(ValidationError):
        ta.validate_python(Decimal('1234.5'))


def test_allow_inf_nan_true():
    ta = TypeAdapter(condecimal(allow_inf_nan=True))
    assert ta.validate_python(Decimal('Infinity')) == Decimal('Infinity')
    assert ta.validate_python(Decimal('NaN')).is_nan()


def test_inf_nan_rejected_by_default():
    ta = TypeAdapter(condecimal())
    with pytest.raises(ValidationError):
        ta.validate_python(Decimal('NaN'))
    with pytest.raises(ValidationError):
        ta.validate_python(Decimal('-Infinity'))


def test_strict_rejects_str():
    ta = TypeAdapter(condecimal(strict=True))
    assert ta.validate_python(Decimal('1')) == Decimal('1')
    with pytest.raises(ValidationError):
        ta.validate_python('1.5')


def test_invalid_input():
    ta = TypeAdapter(condecimal())
    with pytest.raises(ValidationError):
        ta.validate_python('not a number')
    with pytest.raises(ValidationError):
        ta.validate_python(None)


def test_combined_range():
    ta = TypeAdapter(condecimal(gt=0, lt=1))
    assert ta.validate_python('0.5') == Decimal('0.5')
    with pytest.raises(ValidationError):
        ta.validate_python('0')
    with pytest.raises(ValidationError):
        ta.validate_python('1')


def test_docstring_example():
    class ConstrainedExample(BaseModel):
        constrained_decimal: condecimal(gt=Decimal('1.0'))

    m = ConstrainedExample(constrained_decimal=Decimal('1.1'))
    assert m.constrained_decimal == Decimal('1.1')
    with pytest.raises(ValidationError) as exc_info:
        ConstrainedExample(constrained_decimal=Decimal('0.9'))
    err = exc_info.value.errors()[0]
    assert err['loc'] == ('constrained_decimal',)
    assert err['ctx'] == {'gt': Decimal('1.0')}


def test_keyword_only():
    with pytest.raises(TypeError):
        condecimal(True)


def test_none_metadata_when_unset():
    args = typing.get_args(condecimal())
    assert args[1] is None
