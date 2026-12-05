import pytest
from attendance import mark_late


def test_mark_late_new_student_course_date():
    """Test marking a student late when records, course, and date do not exist yet."""
    records = {}
    result = mark_late(records, "S001", "CS101", "2023-10-01")
    
    assert result is True
    assert records == {
        "S001": {
            "CS101": {
                "2023-10-01": "late"
            }
        }
    }


def test_mark_late_existing_student_new_course():
    """Test marking a student late when the student exists but the course does not."""
    records = {
        "S001": {
            "MATH101": {
                "2023-09-01": "present"
            }
        }
    }
    result = mark_late(records, "S001", "CS101", "2023-10-01")
    
    assert result is True
    assert records == {
        "S001": {
            "MATH101": {
                "2023-09-01": "present"
            },
            "CS101": {
                "2023-10-01": "late"
            }
        }
    }


def test_mark_late_existing_student_and_course_new_date():
    """Test marking a student late when both student and course exist, but the date does not."""
    records = {
        "S001": {
            "CS101": {
                "2023-09-01": "absent"
            }
        }
    }
    result = mark_late(records, "S001", "CS101", "2023-10-01")
    
    assert result is True
    assert records == {
        "S001": {
            "CS101": {
                "2023-09-01": "absent",
                "2023-10-01": "late"
            }
        }
    }


def test_mark_late_overwrite_existing_status():
    """Test overwriting an existing status for the same student, course, and date."""
    records = {
        "S001": {
            "CS101": {
                "2023-10-01": "present"
            }
        }
    }
    result = mark_late(records, "S001", "CS101", "2023-10-01")
    
    assert result is True
    assert records == {
        "S001": {
            "CS101": {
                "2023-10-01": "late"
            }
        }
    }


def test_mark_late_empty_strings_as_keys():
    """Test using empty strings for student_id, course_id, and date."""
    records = {}
    result = mark_late(records, "", "", "")
    
    assert result is True
    assert records == {
        "": {
            "": {
                "": "late"
            }
        }
    }


def test_mark_late_mutation_in_place():
    """Verify that the original records dictionary is mutated in place."""
    records = {}
    mark_late(records, "S002", "PHY101", "2023-10-05")
    
    # Check that the passed dictionary was modified directly
    assert len(records) == 1
    assert "S002" in records
