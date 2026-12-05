import pytest

from library import borrow_book


def test_borrow_book_successfully():
    catalog = {1: {"copies": 5, "borrowed": 0}}
    borrowed = {}

    result = borrow_book(catalog, borrowed, 1, 101, "2026-12-05")

    assert result == (True, "Book borrowed")
    assert catalog[1]["borrowed"] == 1
    assert len(borrowed[101]) == 1
    assert borrowed[101][0] == {
        "book_id": 1,
        "borrow_date": "2026-12-05",
        "due_days": 14,
    }


def test_borrow_book_with_custom_due_days():
    catalog = {1: {"copies": 3, "borrowed": 0}}
    borrowed = {}

    result = borrow_book(catalog, borrowed, 1, 101, "2026-12-05", 7)

    assert result == (True, "Book borrowed")
    assert borrowed[101][0]["due_days"] == 7


def test_borrow_book_with_existing_student():
    catalog = {1: {"copies": 3, "borrowed": 0}}
    borrowed = {101: []}

    result = borrow_book(catalog, borrowed, 1, 101, "2026-12-05")

    assert result == (True, "Book borrowed")
    assert len(borrowed[101]) == 1


def test_borrow_book_not_found():
    catalog = {1: {"copies": 3, "borrowed": 0}}
    borrowed = {}

    result = borrow_book(catalog, borrowed, 2, 101, "2026-12-05")

    assert result == (False, "Book not found")
    assert borrowed == {}
    assert catalog[1]["borrowed"] == 0


def test_borrow_book_no_copies_available():
    catalog = {1: {"copies": 2, "borrowed": 2}}
    borrowed = {}

    result = borrow_book(catalog, borrowed, 1, 101, "2026-12-05")

    assert result == (False, "No copies available")
    assert borrowed == {}
    assert catalog[1]["borrowed"] == 2


def test_borrow_book_when_borrowed_exceeds_copies():
    catalog = {1: {"copies": 2, "borrowed": 3}}
    borrowed = {}

    result = borrow_book(catalog, borrowed, 1, 101, "2026-12-05")

    assert result == (False, "No copies available")
    assert catalog[1]["borrowed"] == 3


def test_student_already_has_same_book():
    catalog = {1: {"copies": 5, "borrowed": 1}}
    borrowed = {
        101: [
            {
                "book_id": 1,
                "borrow_date": "2026-12-01",
                "due_days": 14,
            }
        ]
    }

    result = borrow_book(catalog, borrowed, 1, 101, "2026-12-05")

    assert result == (False, "Student already has this book")
    assert catalog[1]["borrowed"] == 1
    assert len(borrowed[101]) == 1


def test_student_can_borrow_different_book():
    catalog = {1: {"copies": 5, "borrowed": 1},
               2: {"copies": 3, "borrowed": 0}}
    borrowed = {
        101: [
            {
                "book_id": 1,
                "borrow_date": "2026-12-01",
                "due_days": 14,
            }
        ]
    }

    result = borrow_book(catalog, borrowed, 2, 101, "2026-12-05")

    assert result == (True, "Book borrowed")
    assert catalog[2]["borrowed"] == 1
    assert len(borrowed[101]) == 2


def test_multiple_students_can_borrow_same_book():
    catalog = {1: {"copies": 5, "borrowed": 0}}
    borrowed = {}

    result1 = borrow_book(catalog, borrowed, 1, 101, "2026-12-05")
    result2 = borrow_book(catalog, borrowed, 1, 102, "2026-12-05")

    assert result1 == (True, "Book borrowed")
    assert result2 == (True, "Book borrowed")
    assert catalog[1]["borrowed"] == 2


def test_last_available_copy_can_be_borrowed():
    catalog = {1: {"copies": 1, "borrowed": 0}}
    borrowed = {}

    result = borrow_book(catalog, borrowed, 1, 101, "2026-12-05")

    assert result == (True, "Book borrowed")
    assert catalog[1]["borrowed"] == 1


def test_no_copies_after_last_copy_is_borrowed():
    catalog = {1: {"copies": 1, "borrowed": 0}}
    borrowed = {}

    borrow_book(catalog, borrowed, 1, 101, "2026-12-05")
    result = borrow_book(catalog, borrowed, 2, 102, "2026-12-05")

    assert result == (False, "Book not found")


def test_zero_copies_available():
    catalog = {1: {"copies": 0, "borrowed": 0}}
    borrowed = {}

    result = borrow_book(catalog, borrowed, 1, 101, "2026-12-05")

    assert result == (False, "No copies available")


def test_borrow_book_with_empty_catalog():
    catalog = {}
    borrowed = {}

    result = borrow_book(catalog, borrowed, 1, 101, "2026-12-05")

    assert result == (False, "Book not found")


def test_borrow_book_preserves_other_students_records():
    catalog = {1: {"copies": 5, "borrowed": 1}}
    borrowed = {
        102: [
            {
                "book_id": 1,
                "borrow_date": "2026-12-01",
                "due_days": 14,
            }
        ]
    }

    result = borrow_book(catalog, borrowed, 1, 101, "2026-12-05")

    assert result == (True, "Book borrowed")
    assert len(borrowed[102]) == 1
    assert len(borrowed[101]) == 1


def test_borrow_book_with_zero_due_days():
    catalog = {1: {"copies": 2, "borrowed": 0}}
    borrowed = {}

    result = borrow_book(catalog, borrowed, 1, 101, "2026-12-05", 0)

    assert result == (True, "Book borrowed")
    assert borrowed[101][0]["due_days"] == 0


def test_borrow_book_with_empty_borrow_date():
    catalog = {1: {"copies": 2, "borrowed": 0}}
    borrowed = {}

    result = borrow_book(catalog, borrowed, 1, 101, "")

    assert result == (True, "Book borrowed")
    assert borrowed[101][0]["borrow_date"] == ""


@pytest.mark.parametrize("book_id", [None, "", 999])
def test_borrow_book_with_invalid_book_id(book_id):
    catalog = {1: {"copies": 2, "borrowed": 0}}
    borrowed = {}

    result = borrow_book(catalog, borrowed, book_id, 101, "2026-12-05")

    assert result == (False, "Book not found")


@pytest.mark.parametrize("student_id", [None, "", 0])
def test_borrow_book_with_different_student_ids(student_id):
    catalog = {1: {"copies": 2, "borrowed": 0}}
    borrowed = {}

    result = borrow_book(catalog, borrowed, 1, student_id, "2026-12-05")

    assert result == (True, "Book borrowed")
    assert student_id in borrowed


@pytest.mark.parametrize("due_days", [-1, 0, 30])
def test_borrow_book_with_various_due_days(due_days):
    catalog = {1: {"copies": 2, "borrowed": 0}}
    borrowed = {}

    result = borrow_book(catalog, borrowed, 1, 101, "2026-12-05", due_days)

    assert result == (True, "Book borrowed")
    assert borrowed[101][0]["due_days"] == due_days
