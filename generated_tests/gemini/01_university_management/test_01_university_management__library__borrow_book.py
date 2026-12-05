import pytest

from library import borrow_book


def test_borrow_book_success_default_due_days():
    catalog = {"B1": {"copies": 3, "borrowed": 1}}
    borrowed = {}

    ok, msg = borrow_book(catalog, borrowed, "B1", "S1", "2026-12-05")

    assert ok is True
    assert msg == "Book borrowed"
    assert catalog["B1"]["borrowed"] == 2
    assert borrowed["S1"] == [
        {"book_id": "B1", "borrow_date": "2026-12-05", "due_days": 14}
    ]


def test_borrow_book_success_custom_due_days_and_existing_student_history():
    catalog = {"B2": {"copies": 2, "borrowed": 0}}
    borrowed = {
        "S1": [{"book_id": "B0", "borrow_date": "2026-11-20", "due_days": 7}]
    }

    ok, msg = borrow_book(catalog, borrowed, "B2", "S1", "2026-12-05", due_days=21)

    assert ok is True
    assert msg == "Book borrowed"
    assert catalog["B2"]["borrowed"] == 1
    assert len(borrowed["S1"]) == 2
    assert borrowed["S1"][-1] == {
        "book_id": "B2",
        "borrow_date": "2026-12-05",
        "due_days": 21,
    }


def test_borrow_last_remaining_copy():
    catalog = {"B3": {"copies": 1, "borrowed": 0}}
    borrowed = {}

    ok, msg = borrow_book(catalog, borrowed, "B3", "S2", "2026-12-05")

    assert ok is True
    assert msg == "Book borrowed"
    assert catalog["B3"]["borrowed"] == 1
    assert catalog["B3"]["copies"] - catalog["B3"]["borrowed"] == 0


def test_book_not_in_catalog():
    catalog = {"B1": {"copies": 2, "borrowed": 0}}
    borrowed = {}

    ok, msg = borrow_book(catalog, borrowed, "MISSING", "S1", "2026-12-05")

    assert ok is False
    assert msg == "Book not found"
    assert borrowed == {}
    assert catalog["B1"]["borrowed"] == 0


def test_no_copies_available_or_overborrowed():
    catalog = {
        "B1": {"copies": 2, "borrowed": 2},
        "B2": {"copies": 1, "borrowed": 3},
    }
    borrowed = {}

    ok1, msg1 = borrow_book(catalog, borrowed, "B1", "S1", "2026-12-05")
    ok2, msg2 = borrow_book(catalog, borrowed, "B2", "S1", "2026-12-05")

    assert ok1 is False
    assert msg1 == "No copies available"
    assert ok2 is False
    assert msg2 == "No copies available"
    assert borrowed == {}


def test_student_already_borrowed_same_book():
    catalog = {"B1": {"copies": 5, "borrowed": 1}}
    borrowed = {
        "S1": [{"book_id": "B1", "borrow_date": "2026-12-01", "due_days": 14}]
    }

    ok, msg = borrow_book(catalog, borrowed, "B1", "S1", "2026-12-05")

    assert ok is False
    assert msg == "Student already has this book"
    assert catalog["B1"]["borrowed"] == 1
    assert len(borrowed["S1"]) == 1


def test_unhashable_book_id_raises_type_error():
    catalog = {"B1": {"copies": 1, "borrowed": 0}}
    borrowed = {}

    with pytest.raises(TypeError):
        borrow_book(catalog, borrowed, ["unhashable"], "S1", "2026-12-05")  # type: ignore[arg-type]


def test_malformed_catalog_entry_raises_key_error():
    catalog = {"B1": {"copies": 2}}
    borrowed = {}

    with pytest.raises(KeyError):
        borrow_book(catalog, borrowed, "B1", "S1", "2026-12-05")
