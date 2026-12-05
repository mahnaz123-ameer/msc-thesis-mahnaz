import pytest
from courses import register_student_for_course

def test_register_success():
    courses = {
        "CS101": {
            "active": True,
            "enrolled": ["S001"],
            "max_students": 3
        }
    }
    success, message = register_student_for_course(courses, "S002", "CS101")
    assert success is True
    assert message == "Registered successfully"
    assert "S002" in courses["CS101"]["enrolled"]

def test_course_not_found():
    courses = {
        "CS101": {
            "active": True,
            "enrolled": [],
            "max_students": 3
        }
    }
    success, message = register_student_for_course(courses, "S001", "CS999")
    assert success is False
    assert message == "Course not found"

def test_course_not_active():
    courses = {
        "CS101": {
            "active": False,
            "enrolled": [],
            "max_students": 3
        }
    }
    success, message = register_student_for_course(courses, "S001", "CS101")
    assert success is False
    assert message == "Course is not active"

def test_student_already_enrolled():
    courses = {
        "CS101": {
            "active": True,
            "enrolled": ["S001"],
            "max_students": 3
        }
    }
    success, message = register_student_for_course(courses, "S001", "CS101")
    assert success is False
    assert message == "Student already enrolled"
    # Ensure no duplicate was appended
    assert courses["CS101"]["enrolled"].count("S001") == 1

def test_course_is_full():
    courses = {
        "CS101": {
            "active": True,
            "enrolled": ["S001", "S002"],
            "max_students": 2
        }
    }
    success, message = register_student_for_course(courses, "S003", "CS101")
    assert success is False
    assert message == "Course is full"
    assert "S003" not in courses["CS101"]["enrolled"]

def test_register_up_to_exact_max_capacity():
    courses = {
        "CS101": {
            "active": True,
            "enrolled": ["S001"],
            "max_students": 2
        }
    }
    success, message = register_student_for_course(courses, "S002", "CS101")
    assert success is True
    assert message == "Registered successfully"
    assert len(courses["CS101"]["enrolled"]) == 2
