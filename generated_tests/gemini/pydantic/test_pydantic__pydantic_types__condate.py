from datetime import date
import pytest
from pydantic import TypeAdapter, ValidationError
from pydantic.types import condate


def test_condate_basic():
    """Test normal valid date validation without specific constraints."""
    DateType = condate()
    ta = TypeAdapter(DateType)

    assert ta.validate_python(date(2023, 5, 15)) == date(2023, 5, 15)
    assert ta.validate_python("2023-05-15") == date(2023, 5, 15)


def test_condate_with_ge_le_constraints():
    """Test date validation with greater-than-or-equal and less-than-or-equal constraints."""
    DateType = condate(ge=date(2023, 1, 1), le=date(2023, 12, 31))
    ta = TypeAdapter(DateType)

    # Valid within bounds
    assert ta.validate_python(date(2023, 6, 15)) == date(2023, 6, 15)
    # Boundary values
    assert ta.validate_python(date(2023, 1, 1)) == date(2023, 1, 1)
    assert ta.validate_python(date(2023, 12, 31)) == date(2023, 12, 31)

    # Out of bounds - too early
    with pytest.raises(ValidationError):
        ta.validate_python(date(2022, 12, 31))

    # Out of bounds - too late
    with pytest.raises(ValidationError):
        ta.validate_python(date(2024, 1, 1))


def test_condate_with_gt_lt_constraints():
    """Test date validation with strictly greater-than and strictly less-than constraints."""
    DateType = condate(gt=date(2023, 5, 1), lt=date(2023, 5, 10))
    ta = TypeAdapter(DateType)

    # Valid strictly between bounds
    assert ta.validate_python(date(2023, 5, 5)) == date(2023, 5, 5)

    # Boundary values (should fail for gt/lt)
    with pytest.raises(ValidationError):
        ta.validate_python(date(2023, 5, 1))

    with pytest.raises(ValidationError):
        ta.validate_python(date(2023, 5, 10))


def test_condate_strict_mode():
    """Test strict mode constraints where string parsing should be disallowed."""
    DateTypeStrict = condate(strict=True)
    ta_strict = TypeAdapter(DateTypeStrict)

    # Date object is valid in strict mode
    assert ta_strict.validate_python(date(2023, 5, 15)) == date(2023, 5, 15)

    # String representation should fail in strict mode
    with pytest.raises(ValidationError):
        ta_strict.validate_python("2023-05-15")

    DateTypeNonStrict = condate(strict=False)
    ta_non_strict = TypeAdapter(DateTypeNonStrict)

    # String representation should succeed in non-strict mode
    assert ta_non_strict.validate_python("2023-05-15") == date(2023, 5, 15)


def test_condate_invalid_inputs():
    """Test invalid input types that cannot be parsed as dates."""
    DateType = condate()
    ta = TypeAdapter(DateType)

    with pytest.raises(ValidationError):
        ta.validate_python(12345)

    with pytest.raises(ValidationError):
        ta.validate_python("not-a-date")

    with pytest.raises(ValidationError):
        ta.validate_python(None)
