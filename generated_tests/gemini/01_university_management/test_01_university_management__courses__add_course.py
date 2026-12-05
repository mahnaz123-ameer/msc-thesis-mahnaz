import pytest
from courses import add_course


def test_add_course_normal():
    courses = {}
    success, message = add_course(courses, "CS101", "Introduction to Computer Science", 3, 30)
    
    assert success is True
    assert message == "Course added"
    assert "CS101" in courses
    assert courses["CS101"] == {
        "name": "Introduction to Computer Science",
        "credits": 3,
        "max_students": 30,
        "enrolled": [],
        "active": True,
    }


def test_add_course_default_max_students():
    courses = {}
    success, message = add_course(courses, "MATH101", "Calculus I", 4)
    
    assert success is True
    assert message == "Course added"
    assert courses["MATH101"]["max_students"] == 40


def test_add_course_already_exists():
    courses = {
        "CS101": {
            "name": "Old Course",
            "credits": 3,
            "max_students": 30,
            "enrolled": [],
            "active": True,
        }
    }
    success, message = add_course(courses, "CS101", "New Course", 4)
    
    assert success is False
    assert message == "Course already exists"
    # Ensure the original course wasn't overwritten
    assert courses["CS101"]["name"] == "Old Course"


def test_add_course_zero_credits():
    courses = {}
    success, message = add_course(courses, "PHYS101", "Physics", 0)
    
    assert success is False
    assert message == "Credits must be positive"
    assert "PHYS101" not in courses


def test_add_course_negative_credits():
    courses = {}
    success, message = add_course(courses, "PHYS101", "Physics", -3)
    
    assert success is False
    assert message == "Credits must be positive"
    assert "PHYS101" not in courses


def test_add_course_zero_max_students():
    courses = {}
    success, message = add_course(courses, "CHEM101", "Chemistry", 3, 0)
    
    assert success is False
    assert message == "Max students must be positive"
    assert "CHEM101" not in courses


def test_add_course_negative_max_students():
    courses = {}
    success, message = add_course(courses, "CHEM101", "Chemistry", 3, -10)
    
    assert success is False
    assert message == "Max students must be positive"
    assert "CHEM101" not in courses
