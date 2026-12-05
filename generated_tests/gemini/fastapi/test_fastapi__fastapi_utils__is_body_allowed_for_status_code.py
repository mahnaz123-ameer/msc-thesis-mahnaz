import pytest
from fastapi.utils import is_body_allowed_for_status_code


@pytest.mark.parametrize(
    "status_code,expected",
    [
        (None, True),
        ("default", True),
        ("1XX", True),
        ("2XX", True),
        ("3XX", True),
        ("4XX", True),
        ("5XX", True),
        (200, True),
        ("200", True),
        (201, True),
        (404, True),
        (500, True),
        (100, False),
        (199, False),
        (204, False),
        ("204", False),
        (205, False),
        (304, False),
    ],
)
def test_is_body_allowed_for_status_code(status_code, expected):
    assert is_body_allowed_for_status_code(status_code) is expected


def test_is_body_allowed_for_status_code_invalid_string_raises():
    with pytest.raises(ValueError):
        is_body_allowed_for_status_code("invalid")
