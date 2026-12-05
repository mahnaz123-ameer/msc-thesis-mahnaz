import pytest
from fastapi._body_limit import validate_max_body_size


def test_none_is_valid():
    assert validate_max_body_size(None) is None


def test_zero_is_valid():
    assert validate_max_body_size(0) is None


def test_positive_is_valid():
    assert validate_max_body_size(1024) is None


def test_large_positive_is_valid():
    assert validate_max_body_size(10**15) is None


def test_negative_raises():
    with pytest.raises(ValueError, match="non-negative integer or None"):
        validate_max_body_size(-1)


def test_large_negative_raises():
    with pytest.raises(ValueError):
        validate_max_body_size(-(10**9))


def test_true_raises():
    with pytest.raises(ValueError):
        validate_max_body_size(True)


def test_false_raises():
    with pytest.raises(ValueError):
        validate_max_body_size(False)


def test_float_raises():
    with pytest.raises(ValueError):
        validate_max_body_size(1.0)


def test_string_raises():
    with pytest.raises(ValueError):
        validate_max_body_size("100")


def test_list_raises():
    with pytest.raises(ValueError):
        validate_max_body_size([100])


def test_int_subclass_accepted():
    class MyInt(int):
        pass

    assert validate_max_body_size(MyInt(5)) is None


def test_missing_argument_raises():
    with pytest.raises(TypeError):
        validate_max_body_size()
