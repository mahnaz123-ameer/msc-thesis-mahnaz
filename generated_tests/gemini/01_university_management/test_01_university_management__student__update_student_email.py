from student import update_student_email
import pytest

def test_update_student_email_success():
    students = {
        101: {"name": "Alice", "email": "alice@example.com"}
    }
    success, message = update_student_email(students, 101, "NEW.alice@EXAMPLE.com")
    
    assert success is True
    assert message == "Email updated"
    assert students[101]["email"] == "new.alice@example.com"

def test_update_student_email_not_found():
    students = {
        101: {"name": "Alice", "email": "alice@example.com"}
    }
    success, message = update_student_email(students, 999, "new@example.com")
    
    assert success is False
    assert message == "Student not found"
    # Ensure original student data remains untouched
    assert students[101]["email"] == "alice@example.com"

@pytest.mark.parametrize("invalid_email", [
    "invalidemail.com",      # Missing '@'
    "invalid@com",           # Missing '.'
    "invalidemail",          # Missing both '@' and '.'
    "@domain.com",           # Valid chars loosely, but let's stick strictly to function logic: missing '.' or '@'
    "user@domain"            # Missing '.'
])
def test_update_student_email_invalid_format(invalid_email):
    students = {
        101: {"name": "Alice", "email": "alice@example.com"}
    }
    success, message = update_student_email(students, 101, invalid_email)
    
    assert success is False
    assert message == "Invalid email address"
    assert students[101]["email"] == "alice@example.com"
