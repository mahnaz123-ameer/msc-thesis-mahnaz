import pytest
from fastapi._body_limit import validate_max_body_size


def test_validate_max_body_size_valid_values():
    assert validate_max_body_size(None) is None
    assert validate_max_body_size(0) is None
    assert validate_max_body_size(1024) is None


@pytest.mark.parametrize("bad_val", [-1, -100, True, False, 1.5, "100"])
def test_validate_max_body_size_invalid_raises(bad_val):
    with pytest.raises(ValueError, match="non-negative integer or None"):
        validate_max_body_size(bad_val)  # type: ignore[arg-type]
