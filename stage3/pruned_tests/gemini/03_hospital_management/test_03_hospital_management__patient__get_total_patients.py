import pytest
from patient import get_total_patients


def test_get_total_patients_normal():
    """Test with a standard list of patient dictionaries or records."""
    patients = [
        {"id": 1, "name": "Alice"},
        {"id": 2, "name": "Bob"},
        {"id": 3, "name": "Charlie"}
    ]
    assert get_total_patients(patients) == 3


def test_get_total_patients_empty():
    """Test with an empty list of patients."""
    patients = []
    assert get_total_patients(patients) == 0


def test_get_total_patients_single():
    """Test with a list containing a single patient."""
    patients = [{"id": 1, "name": "Alice"}]
    assert get_total_patients(patients) == 1


def test_get_total_patients_tuple():
    """Test with other sequence types that support len(), like a tuple."""
    patients = (("Alice", 30), ("Bob", 25))
    assert get_total_patients(patients) == 2


def test_get_total_patients_invalid_type():
    """Test that passing a non-sized type (like an int or None) raises a TypeError."""
    with pytest.raises(TypeError):
        get_total_patients(None)

    with pytest.raises(TypeError):
        get_total_patients(123)
