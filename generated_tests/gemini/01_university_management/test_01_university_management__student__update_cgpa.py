import pytest
from student import update_cgpa


@pytest.fixture
def sample_students():
    return {
        "S001": {"name": "Alice", "cgpa": 3.5},
        "S002": {"name": "Bob", "cgpa": 2.8},
    }


def test_update_cgpa_normal(sample_students):
    success, message = update_cgpa(sample_students, "S001", 3.85)
    assert success is True
    assert message == "CGPA updated"
    assert sample_students["S001"]["cgpa"] == 3.85


def test_update_cgpa_rounding(sample_students):
    success, message = update_cgpa(sample_students, "S001", 3.756)
    assert success is True
    assert message == "CGPA updated"
    assert sample_students["S001"]["cgpa"] == 3.76


def test_update_cgpa_boundary_min(sample_students):
    success, message = update_cgpa(sample_students, "S002", 0.0)
    assert success is True
    assert message == "CGPA updated"
    assert sample_students["S002"]["cgpa"] == 0.0


def test_update_cgpa_boundary_max(sample_students):
    success, message = update_cgpa(sample_students, "S002", 4.0)
    assert success is True
    assert message == "CGPA updated"
    assert sample_students["S002"]["cgpa"] == 4.0


def test_update_cgpa_student_not_found(sample_students):
    success, message = update_cgpa(sample_students, "S999", 3.5)
    assert success is False
    assert message == "Student not found"


def test_update_cgpa_invalid_below_range(sample_students):
    success, message = update_cgpa(sample_students, "S001", -0.1)
    assert success is False
    assert message == "CGPA must be between 0.0 and 4.0"
    # Ensure original CGPA was not mutated
    assert sample_students["S001"]["cgpa"] == 3.5


def test_update_cgpa_invalid_above_range(sample_students):
    success, message = update_cgpa(sample_students, "S001", 4.01)
    assert success is False
    assert message == "CGPA must be between 0.0 and 4.0"
    # Ensure original CGPA was not mutated
    assert sample_students["S001"]["cgpa"] == 3.5
