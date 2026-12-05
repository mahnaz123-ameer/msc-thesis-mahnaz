import pytest
from attendance import mark_present


def test_mark_present_new_student_course_date():
    """Test marking present when records are completely empty."""
    records = {}
    result = mark_present(records, "S1", "CS101", "2023-10-01")
    
    assert result is True
    assert records == {
        "S1": {
            "CS101": {
                "2023-10-01": "present"
            }
        }
    }


def test_mark_present_existing_student_new_course():
    """Test marking present for an existing student but a new course."""
    records = {
        "S1": {
            "CS101": {
                "2023-10-01": "present"
            }
        }
    }
    result = mark_present(records, "S1", "MATH101", "2023-10-02")
    
    assert result is True
    assert records == {
        "S1": {
            "CS101": {
                "2023-10-01": "present"
            },
            "MATH101": {
                "2023-10-02": "present"
            }
        }
    }


def test_mark_present_existing_student_existing_course_new_date():
    """Test marking present for an existing student and course, but a new date."""
    records = {
        "S1": {
            "CS101": {
                "2023-10-01": "present"
            }
        }
    }
    result = mark_present(records, "S1", "CS101", "2023-10-03")
    
    assert result is True
    assert records == {
        "S1": {
            "CS101": {
                "2023-10-01": "present",
                "2023-10-03": "present"
            }
        }
    }


def test_mark_present_overwrite_existing_status():
    """Test overwriting an existing date entry (e.g., if it was previously 'absent')."""
    records = {
        "S1": {
            "CS101": {
                "2023-10-01": "absent"
            }
        }
    }
    result = mark_present(records, "S1", "CS101", "2023-10-01")
    
    assert result is True
    assert records == {
        "S1": {
            "CS101": {
                "2023-10-01": "present"
            }
        }
    }


def test_mark_present_none_values():
    """Test handling of None as valid identifier inputs if supported by dictionaries."""
    records = {}
    result = mark_present(records, None, None, None)
    
    assert result is True
    assert records == {
        None: {
            None: {
                None: "present"
            }
        }
    }
