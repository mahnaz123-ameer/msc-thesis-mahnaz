import typing
from datetime import date

import pytest
from pydantic import TypeAdapter, ValidationError

from pydantic.types import condate


def test_returns_annotated_date():
    tp = condate()
    assert typing.get_origin(tp) is typing.Annotated
    assert typing.get_args(tp)[0] is date


def test_no_strict_gives_none_metadata():
    args = typing.get_args(condate())
    assert None in args[1:]


def test_strict_metadata_is_included():
    args = typing.get_args(condate(strict=True))
    strict_items = [a for a in args[1:] if type(a).__name__ == "Strict"]
    assert len(strict_items) == 1
    assert strict_items[0].strict is True


def test_interval_metadata_values():
    lo, hi = date(2020, 1, 1), date(2020, 12, 31)
    args = typing.get_args(condate(gt=lo, lt=hi))
    interval = args[-1]
    assert type(interval).__name__ == "Interval"
    assert interval.gt == lo
    assert interval.lt == hi
    assert interval.ge is None
    assert interval.le is None


def test_validation_within_bounds():
    ta = TypeAdapter(condate(ge=date(2020, 1, 1), le=date(2020, 12, 31)))
    assert ta.validate_python(date(2020, 6, 1)) == date(2020, 6, 1)


def test_ge_boundary_is_inclusive():
    ta = TypeAdapter(condate(ge=date(2020, 1, 1)))
    assert ta.validate_python(date(2020, 1, 1)) == date(2020, 1, 1)


def test_gt_boundary_is_exclusive():
    ta = TypeAdapter(condate(gt=date(2020, 1, 1)))
    with pytest.raises(ValidationError):
        ta.validate_python(date(2020, 1, 1))


def test_lt_violation_raises():
    ta = TypeAdapter(condate(lt=date(2020, 1, 1)))
    with pytest.raises(ValidationError):
        ta.validate_python(date(2021, 1, 1))


def test_le_boundary_is_inclusive():
    ta = TypeAdapter(condate(le=date(2020, 1, 1)))
    assert ta.validate_python(date(2020, 1, 1)) == date(2020, 1, 1)


def test_lax_mode_accepts_iso_string():
    ta = TypeAdapter(condate())
    assert ta.validate_python("2020-05-17") == date(2020, 5, 17)


def test_strict_mode_rejects_string():
    ta = TypeAdapter(condate(strict=True))
    with pytest.raises(ValidationError):
        ta.validate_python("2020-05-17")


def test_invalid_value_raises():
    ta = TypeAdapter(condate())
    with pytest.raises(ValidationError):
        ta.validate_python("not a date")


def test_positional_argument_raises_type_error():
    with pytest.raises(TypeError):
        condate(True)
