import pytest
from fastapi.utils import is_body_allowed_for_status_code


def test_none_allowed():
    assert is_body_allowed_for_status_code(None) is True


@pytest.mark.parametrize("code", [200, 201, 202, 400, 404, 500, 503])
def test_regular_codes_allowed(code):
    assert is_body_allowed_for_status_code(code) is True


@pytest.mark.parametrize("code", [100, 101, 102, 103, 199])
def test_informational_not_allowed(code):
    assert is_body_allowed_for_status_code(code) is False


@pytest.mark.parametrize("code", [204, 205, 304])
def test_no_content_codes_not_allowed(code):
    assert is_body_allowed_for_status_code(code) is False


def test_boundary_200_allowed():
    assert is_body_allowed_for_status_code(200) is True


def test_boundary_199_not_allowed():
    assert is_body_allowed_for_status_code(199) is False


def test_206_allowed():
    assert is_body_allowed_for_status_code(206) is True


def test_303_and_305_allowed():
    assert is_body_allowed_for_status_code(303) is True
    assert is_body_allowed_for_status_code(305) is True


@pytest.mark.parametrize("code", ["default", "1XX", "2XX", "3XX", "4XX", "5XX"])
def test_patterned_strings_allowed(code):
    assert is_body_allowed_for_status_code(code) is True


def test_string_numeric_allowed():
    assert is_body_allowed_for_status_code("200") is True


def test_string_numeric_204_not_allowed():
    assert is_body_allowed_for_status_code("204") is False


def test_string_numeric_100_not_allowed():
    assert is_body_allowed_for_status_code("100") is False


def test_zero_and_negative_not_allowed():
    assert is_body_allowed_for_status_code(0) is False
    assert is_body_allowed_for_status_code(-1) is False


def test_large_code_allowed():
    assert is_body_allowed_for_status_code(999) is True


def test_lowercase_pattern_invalid():
    with pytest.raises(ValueError):
        is_body_allowed_for_status_code("2xx")


def test_non_numeric_string_raises():
    with pytest.raises(ValueError):
        is_body_allowed_for_status_code("abc")


def test_empty_string_raises():
    with pytest.raises(ValueError):
        is_body_allowed_for_status_code("")


def test_list_raises():
    with pytest.raises(TypeError):
        is_body_allowed_for_status_code([200])
