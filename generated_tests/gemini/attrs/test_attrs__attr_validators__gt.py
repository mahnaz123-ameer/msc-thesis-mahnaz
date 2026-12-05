import pytest
from attr.validators import gt
from attrs import define, field


@define
class Sample:
    x: int = field(validator=gt(10))


def test_gt_normal_case():
    """Values strictly greater than 'val' pass validation."""
    instance = Sample(x=11)
    assert instance.x == 11

    instance2 = Sample(x=100)
    assert instance2.x == 100


def test_gt_equal_to_bound():
    """Values equal to 'val' raise a ValueError."""
    with pytest.raises(ValueError) as exc_info:
        Sample(x=10)
    
    assert "must be > 10: 10" in str(exc_info.value)


def test_gt_less_than_bound():
    """Values less than 'val' raise a ValueError."""
    with pytest.raises(ValueError) as exc_info:
        Sample(x=9)
    
    assert "must be > 10: 9" in str(exc_info.value)


def test_gt_different_types():
    """Comparing incompatible types (if not handled by the operator) raises TypeError or ValueError."""
    # Depending on Python version, comparing int and string with > raises TypeError.
    # The validator itself uses operator.gt, so it will propagate the TypeError.
    @define
    class MixedTypeSample:
        x: any = field(validator=gt(10))

    with pytest.raises((TypeError, ValueError)):
        MixedTypeSample(x="not a number")


def test_gt_repr():
    """The validator has a helpful repr string."""
    validator = gt(5)
    assert repr(validator) == "<_NumberValidator validator (> 5)>"
