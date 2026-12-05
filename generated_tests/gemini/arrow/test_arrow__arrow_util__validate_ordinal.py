import datetime
import pytest
from arrow.util import validate_ordinal


def test_validate_ordinal_valid():
    validate_ordinal(1)
    validate_ordinal(738885)
    validate_ordinal(datetime.datetime.max.toordinal())


@pytest.mark.parametrize("bad_type", [True, False, 1.5, "1", None, []])
def test_validate_ordinal_invalid_type(bad_type):
    with pytest.raises(TypeError, match="integer"):
        validate_ordinal(bad_type)


def test_validate_ordinal_out_of_range():
    max_ord = datetime.datetime.max.toordinal()
    with pytest.raises(ValueError, match="out of range"):
        validate_ordinal(0)
    with pytest.raises(ValueError, match="out of range"):
        validate_ordinal(-5)
    with pytest.raises(ValueError, match="out of range"):
        validate_ordinal(max_ord + 1)
