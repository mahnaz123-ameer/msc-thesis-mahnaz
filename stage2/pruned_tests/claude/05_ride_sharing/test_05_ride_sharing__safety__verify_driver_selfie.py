import pytest
from safety import verify_driver_selfie


def test_true_passes():
    assert verify_driver_selfie(True) is True


def test_false_fails():
    assert verify_driver_selfie(False) is False


def test_none_fails():
    assert verify_driver_selfie(None) is False


def test_integer_one_is_not_true():
    assert verify_driver_selfie(1) is False


def test_truthy_string_fails():
    assert verify_driver_selfie("True") is False
    assert verify_driver_selfie("yes") is False


def test_zero_fails():
    assert verify_driver_selfie(0) is False


def test_empty_containers_fail():
    assert verify_driver_selfie([]) is False
    assert verify_driver_selfie({}) is False


def test_non_empty_container_fails():
    assert verify_driver_selfie([True]) is False


def test_returns_bool():
    assert isinstance(verify_driver_selfie("anything"), bool)


def test_missing_argument_raises_type_error():
    with pytest.raises(TypeError):
        verify_driver_selfie()
