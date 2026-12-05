import pytest
from courses import get_active_courses


def test_get_active_courses_normal():
    """Test retrieving active courses from a mix of active and inactive courses."""
    courses = {
        "CS101": {"name": "Intro to Computer Science", "active": True},
        "MATH201": {"name": "Calculus II", "active": False},
        "PHYS101": {"name": "Physics I", "active": True},
    }
    
    expected = {
        "CS101": {"name": "Intro to Computer Science", "active": True},
        "PHYS101": {"name": "Physics I", "active": True},
    }
    
    assert get_active_courses(courses) == expected


def test_get_active_courses_all_active():
    """Test when all courses in the dictionary are active."""
    courses = {
        "ENG101": {"name": "English Composition", "active": True},
        "HIST101": {"name": "World History", "active": True},
    }
    
    assert get_active_courses(courses) == courses


def test_get_active_courses_all_inactive():
    """Test when all courses in the dictionary are inactive."""
    courses = {
        "CHEM101": {"name": "General Chemistry", "active": False},
        "BIO101": {"name": "General Biology", "active": False},
    }
    
    assert get_active_courses(courses) == {}


def test_get_active_courses_empty():
    """Test with an empty dictionary of courses."""
    courses = {}
    
    assert get_active_courses(courses) == {}


def test_get_active_courses_missing_active_key():
    """Test handling of dictionaries where the 'active' key is missing."""
    courses = {
        "ART101": {"name": "Art History"},  # Missing 'active' key
    }
    
    with pytest.raises(KeyError):
        get_active_courses(courses)


def test_get_active_courses_invalid_input_type():
    """Test handling of invalid input types (e.g., passing a list instead of a dict)."""
    courses = [
        {"cid": "CS101", "name": "Computer Science", "active": True}
    ]
    
    with pytest.raises(AttributeError):
        get_active_courses(courses)
