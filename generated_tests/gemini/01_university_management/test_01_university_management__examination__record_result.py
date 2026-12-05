import pytest
from examination import record_result

@pytest.fixture
def sample_exams():
    return {
        "EXAM101": {
            "results": {}
        },
        "EXAM102": {
            "results": {
                "S001": 85
            }
        }
    }

def test_record_result_success(sample_exams):
    success, message = record_result(sample_exams, "EXAM101", "S001", 95)
    assert success is True
    assert message == "Result recorded"
    assert sample_exams["EXAM101"]["results"]["S001"] == 95

def test_record_result_overwrite_existing(sample_exams):
    success, message = record_result(sample_exams, "EXAM102", "S001", 90)
    assert success is True
    assert message == "Result recorded"
    assert sample_exams["EXAM102"]["results"]["S001"] == 90

def test_record_result_exam_not_found(sample_exams):
    success, message = record_result(sample_exams, "INVALID_EXAM", "S001", 75)
    assert success is False
    assert message == "Exam not found"

@pytest.mark.parametrize("invalid_marks", [-1, 101, -50, 150])
def test_record_result_invalid_marks_out_of_bounds(sample_exams, invalid_marks):
    success, message = record_result(sample_exams, "EXAM101", "S001", invalid_marks)
    assert success is False
    assert message == "Marks must be between 0 and 100"
    assert "S001" not in sample_exams["EXAM101"]["results"]

@pytest.mark.parametrize("boundary_marks", [0, 100])
def test_record_result_boundary_marks(sample_exams, boundary_marks):
    success, message = record_result(sample_exams, "EXAM101", "S002", boundary_marks)
    assert success is True
    assert message == "Result recorded"
    assert sample_exams["EXAM101"]["results"]["S002"] == boundary_marks
