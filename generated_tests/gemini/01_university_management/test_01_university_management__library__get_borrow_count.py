from library import get_borrow_count


def test_student_with_multiple_books():
    """Test when the student has borrowed multiple books."""
    borrowed = {
        "student_1": ["Book A", "Book B", "Book C"],
        "student_2": ["Book D"]
    }
    assert get_borrow_count(borrowed, "student_1") == 3


def test_student_with_single_book():
    """Test when the student has borrowed exactly one book."""
    borrowed = {
        "student_1": ["Book A"],
        "student_2": ["Book B", "Book C"]
    }
    assert get_borrow_count(borrowed, "student_1") == 1


def test_student_with_no_books_in_list():
    """Test when the student exists in the dictionary but their list is empty."""
    borrowed = {
        "student_1": []
    }
    assert get_borrow_count(borrowed, "student_1") == 0


def test_student_not_in_dictionary():
    """Test when the student ID is not present in the borrowed dictionary."""
    borrowed = {
        "student_1": ["Book A"]
    }
    assert get_borrow_count(borrowed, "non_existent_student") == 0


def test_empty_borrowed_dictionary():
    """Test when the borrowed dictionary is completely empty."""
    borrowed = {}
    assert get_borrow_count(borrowed, "student_1") == 0


def test_none_student_id():
    """Test behavior when student_id is None."""
    borrowed = {
        None: ["Book A", "Book B"]
    }
    assert get_borrow_count(borrowed, None) == 2


def test_none_student_id_not_found():
    """Test when student_id is None and not in the dictionary."""
    borrowed = {
        "student_1": ["Book A"]
    }
    assert get_borrow_count(borrowed, None) == 0
