import pytest
from library import has_exceeded_borrow_limit

# Mocking the get_borrow_count function which is used inside has_exceeded_borrow_limit.
# Since the function relies on get_borrow_count in the same module, we monkeypatch or 
# define/mock it if necessary. Wait, the prompt says "Import the function with exactly 
# this line: from library import has_exceeded_borrow_limit". Let's check how get_borrow_count 
# is accessed. If it's in module `library`, we can patch `library.get_borrow_count`.

import library

def test_has_exceeded_limit_true(monkeypatch):
    monkeypatch.setattr(library, 'get_borrow_count', lambda b, s: 5)
    assert has_exceeded_borrow_limit({}, "S100", max_books=5) is True

def test_has_exceeded_limit_higher(monkeypatch):
    monkeypatch.setattr(library, 'get_borrow_count', lambda b, s: 7)
    assert has_exceeded_borrow_limit({}, "S100", max_books=5) is True

def test_has_exceeded_limit_false(monkeypatch):
    monkeypatch.setattr(library, 'get_borrow_count', lambda b, s: 3)
    assert has_exceeded_borrow_limit({}, "S100", max_books=5) is False

def test_has_exceeded_limit_zero(monkeypatch):
    monkeypatch.setattr(library, 'get_borrow_count', lambda b, s: 0)
    assert has_exceeded_borrow_limit({}, "S100", max_books=5) is False

def test_has_exceeded_limit_default_max(monkeypatch):
    # Default max_books is 5
    monkeypatch.setattr(library, 'get_borrow_count', lambda b, s: 5)
    assert has_exceeded_borrow_limit({}, "S100") is True

    monkeypatch.setattr(library, 'get_borrow_count', lambda b, s: 4)
    assert has_exceeded_borrow_limit({}, "S100") is False

def test_has_exceeded_limit_custom_max(monkeypatch):
    monkeypatch.setattr(library, 'get_borrow_count', lambda b, s: 2)
    assert has_exceeded_borrow_limit({}, "S100", max_books=2) is True

    monkeypatch.setattr(library, 'get_borrow_count', lambda b, s: 1)
    assert has_exceeded_borrow_limit({}, "S100", max_books=2) is False

def test_has_exceeded_limit_invalid_max_books_type(monkeypatch):
    # Edge/Invalid input case: max_books is passed as something incompatible, 
    # though Python might raise a TypeError during comparison.
    monkeypatch.setattr(library, 'get_borrow_count', lambda b, s: 3)
    with pytest.raises(TypeError):
        has_exceeded_borrow_limit({}, "S100", max_books="three")

def test_has_exceeded_limit_none_student(monkeypatch):
    # Edge/Invalid input case: student_id is None
    monkeypatch.setattr(library, 'get_borrow_count', lambda b, s: 0)
    assert has_exceeded_borrow_limit({}, None, max_books=5) is False
