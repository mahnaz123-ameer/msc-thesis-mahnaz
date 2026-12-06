import pytest
from courses import drop_course


def test_drop_course_success():
    """Test successfully dropping a student from a course."""
    courses = {
        "CS101": {
            "enrolled": ["S001", "S002"]
        }
    }
    success, message = drop_course(courses, "S001", "CS101")
    
    assert success is True
    assert message == "Course dropped"
    assert "S001" not in courses["CS101"]["enrolled"]
    assert "S002" in courses["CS101"]["enrolled"]


def test_drop_course_not_found():
    """Test dropping a student from a course that does not exist."""
    courses = {
        "CS101": {
            "enrolled": ["S001"]
        }
    }
    success, message = drop_course(courses, "S001", "MATH101")
    
    assert success is False
    assert message == "Course not found"


def test_drop_course_student_not_enrolled():
    """Test dropping a student who is not enrolled in the specified course."""
    courses = {
        "CS101": {
            "enrolled": ["S001"]
        }
    }
    success, message = drop_course(courses, "S999", "CS101")
    
    assert success is False
    assert message == "Student not enrolled in this course"
    assert courses["CS101"]["enrolled"] == ["S001"]


def test_drop_course_empty_courses_dict():
    """Test dropping a course when the courses dictionary is empty."""
    courses = {}
    success, message = drop_course(courses, "S001", "CS101")
    
    assert success is False
    assert message == "Course not found"


def test_drop_course_empty_enrolled_list():
    """Test dropping a student when the course has no enrolled students."""
    courses = {
        "CS101": {
            "enrolled": []
        }
    }
    success, message = drop_course(courses, "S001", "CS101")
    
    assert success is False
    assert message == "Student not enrolled in this course"
