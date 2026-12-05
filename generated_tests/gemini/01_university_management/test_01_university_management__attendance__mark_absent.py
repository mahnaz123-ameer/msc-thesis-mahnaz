from attendance import mark_absent
import pytest


def test_mark_absent_new_student_course_date():
    records = {}
    result = mark_absent(records, "S101", "CS101", "2023-10-01")
    
    assert result is True
    assert records == {
        "S101": {
            "CS101": {
                "2023-10-01": "absent"
            }
        }
    }


def test_mark_absent_existing_student_new_course():
    records = {
        "S101": {
            "MATH101": {
                "2023-09-15": "present"
            }
        }
    }
    result = mark_absent(records, "S101", "CS101", "2023-10-01")
    
    assert result is True
    assert records["S101"]["CS101"]["2023-10-01"] == "absent"
    assert records["S101"]["MATH101"]["2023-09-15"] == "present"


def test_mark_absent_existing_course_new_date():
    records = {
        "S101": {
            "CS101": {
                "2023-10-01": "present"
            }
        }
    }
    result = mark_absent(records, "S101", "CS101", "2023-10-02")
    
    assert result is True
    assert records["S101"]["CS101"]["2023-10-01"] == "present"
    assert records["S101"]["CS101"]["2023-10-02"] == "absent"


def test_mark_absent_overwrite_existing_status():
    records = {
        "S101": {
            "CS101": {
                "2023-10-01": "present"
            }
        }
    }
    result = mark_absent(records, "S101", "CS101", "2023-10-01")
    
    assert result is True
    assert records["S101"]["CS101"]["2023-10-01"] == "absent"


def test_mark_absent_with_edge_case_types():
    records = {}
    # Using integer IDs or tuple dates if allowed/passed
    result = mark_absent(records, 1, 101, ("2023", 10, 1))
    
    assert result is True
    assert records[1][101][("2023", 10, 1)] == "absent"
