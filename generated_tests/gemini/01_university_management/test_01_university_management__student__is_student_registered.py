import pytest
from student import is_student_registered


def test_student_registered_in_list():
    """Test when the student ID is present in a list."""
    students = [101, 102, 103, 104]
    assert is_student_registered(students, 102) is True


def test_student_not_registered_in_list():
    """Test when the student ID is not present in a list."""
    students = [101, 102, 103, 104]
    assert is_student_registered(students, 999) is False


def test_student_registered_in_set():
    """Test when the students collection is a set and ID is present."""
    students = {201, 202, 203}
    assert is_student_registered(students, 201) is True


def test_student_not_registered_in_set():
    """Test when the students collection is a set and ID is not present."""
    students = {201, 202, 203}
    assert is_student_registered(students, 299) is False


def test_student_registered_in_dict_keys():
    """Test when the students collection is a dictionary (checking keys)."""
    students = {301: "Alice", 302: "Bob"}
    assert is_student_registered(students, 301) is True


def test_student_not_registered_in_dict_keys():
    """Test when the students collection is a dictionary and key is missing."""
    students = {301: "Alice", 302: "Bob"}
    assert is_student_registered(students, 303) is False


def test_empty_collection():
    """Test with an empty collection of students."""
    students = []
    assert is_student_registered(students, 101) is False


def test_string_student_id():
    """Test with string student IDs."""
    students = ["S001", "S002", "S003"]
    assert is_student_registered(students, "S002") is True
    assert is_student_registered(students, "S999") is False


def test_mixed_type_collection():
    """Test with a collection containing mixed types."""
    students = [101, "S102", 103.5]
    assert is_student_registered(students, "S102") is True
    assert is_student_registered(students, 101) is True
    assert is_student_registered(students, 102) is False


def test_none_student_id():
    """Test checking for None as a student ID."""
    students = [101, 102, None]
    assert is_student_registered(students, None) is True
    assert is_student_registered([101, 102], None) is False
