import pytest
from safety import verify_driver_selfie


def test_verify_driver_selfie_true():
    """Test that verification returns True when selfie_verified is strictly True."""
    assert verify_driver_selfie(True) is True


def test_verify_driver_selfie_false():
    """Test that verification returns False when selfie_verified is False."""
    assert verify_driver_selfie(False) is False


def test_verify_driver_selfie_truthy_values():
    """Test that truthy values other than boolean True return False (strict boolean check)."""
    assert verify_driver_selfie(1) is False
    assert verify_driver_selfie("True") is False
    assert verify_driver_selfie([True]) is False


def test_verify_driver_selfie_falsy_values():
    """Test that falsy values other than boolean False return False."""
    assert verify_driver_selfie(0) is False
    assert verify_driver_selfie("") is False
    assert verify_driver_selfie(None) is False
