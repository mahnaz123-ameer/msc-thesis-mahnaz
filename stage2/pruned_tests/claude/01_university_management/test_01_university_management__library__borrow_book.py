import copy
from datetime import date

import pytest

from library import borrow_book


# ---------- Helpers ----------

def make_catalog():
    return {
        "B1": {"title": "Algorithms", "copies": 3, "borrowed": 0},
        "B2": {"title": "Databases", "copies": 1, "borrowed": 0},
        "B3": {"title": "Networks", "copies": 2, "borrowed": 2},
    }


BORROW_DATE = date(2026, 1, 10)


# ---------- Normal cases ----------

def test_successful_borrow_returns_true_and_message():
    catalog = make_catalog()
    borrowed = {}
    result = borrow_book(catalog, borrowed, "B1", "S1", BORROW_DATE)
    assert result == (True, "Book borrowed")


def test_successful_borrow_increments_borrowed_count():
    catalog = make_catalog()
    borrowed = {}
    borrow_book(catalog, borrowed, "B1", "S1", BORROW_DATE)
    assert catalog["B1"]["borrowed"] == 1


def test_successful_borrow_does_not_change_copies():
    catalog = make_catalog()
    borrowed = {}
    borrow_book(catalog, borrowed, "B1", "S1", BORROW_DATE)
    assert catalog["B1"]["copies"] == 3


def test_successful_borrow_creates_student_record():
    catalog = make_catalog()
    borrowed = {}
    borrow_book(catalog, borrowed, "B1", "S1", BORROW_DATE)
    assert borrowed == {
        "S1": [{"book_id": "B1", "borrow_date": BORROW_DATE, "due_days": 14}]
    }


def test_default_due_days_is_14():
    catalog = make_catalog()
    borrowed = {}
    borrow_book(catalog, borrowed, "B1", "S1", BORROW_DATE)
    assert borrowed["S1"][0]["due_days"] == 14


def test_custom_due_days_is_stored():
    catalog = make_catalog()
    borrowed = {}
    borrow_book(catalog, borrowed, "B1", "S1", BORROW_DATE, due_days=7)
    assert borrowed["S1"][0]["due_days"] == 7


def test_due_days_passed_positionally():
    catalog = make_catalog()
    borrowed = {}
    borrow_book(catalog, borrowed, "B1", "S1", BORROW_DATE, 21)
    assert borrowed["S1"][0]["due_days"] == 21


def test_borrow_date_is_stored_as_given():
    catalog = make_catalog()
    borrowed = {}
    borrow_book(catalog, borrowed, "B1", "S1", "2026-01-10")
    assert borrowed["S1"][0]["borrow_date"] == "2026-01-10"


def test_existing_student_can_borrow_a_different_book():
    catalog = make_catalog()
    borrowed = {}
    borrow_book(catalog, borrowed, "B1", "S1", BORROW_DATE)
    result = borrow_book(catalog, borrowed, "B2", "S1", BORROW_DATE)
    assert result == (True, "Book borrowed")
    assert [b["book_id"] for b in borrowed["S1"]] == ["B1", "B2"]


def test_existing_record_is_appended_not_replaced():
    catalog = make_catalog()
    existing = {"book_id": "B9", "borrow_date": BORROW_DATE, "due_days": 14}
    borrowed = {"S1": [existing]}
    borrow_book(catalog, borrowed, "B1", "S1", BORROW_DATE)
    assert borrowed["S1"][0] is existing
    assert len(borrowed["S1"]) == 2


def test_different_students_can_borrow_same_book():
    catalog = make_catalog()
    borrowed = {}
    assert borrow_book(catalog, borrowed, "B1", "S1", BORROW_DATE)[0] is True
    assert borrow_book(catalog, borrowed, "B1", "S2", BORROW_DATE)[0] is True
    assert catalog["B1"]["borrowed"] == 2
    assert set(borrowed) == {"S1", "S2"}


def test_other_catalog_entries_unchanged():
    catalog = make_catalog()
    before = copy.deepcopy(catalog)
    borrowed = {}
    borrow_book(catalog, borrowed, "B1", "S1", BORROW_DATE)
    assert catalog["B2"] == before["B2"]
    assert catalog["B3"] == before["B3"]


def test_other_students_records_unchanged():
    catalog = make_catalog()
    other = [{"book_id": "B2", "borrow_date": BORROW_DATE, "due_days": 14}]
    borrowed = {"S2": other}
    borrow_book(catalog, borrowed, "B1", "S1", BORROW_DATE)
    assert borrowed["S2"] == [
        {"book_id": "B2", "borrow_date": BORROW_DATE, "due_days": 14}
    ]


# ---------- Edge cases: availability ----------

def test_last_available_copy_can_be_borrowed():
    catalog = make_catalog()
    borrowed = {}
    result = borrow_book(catalog, borrowed, "B2", "S1", BORROW_DATE)
    assert result == (True, "Book borrowed")
    assert catalog["B2"]["borrowed"] == 1


def test_no_copies_available_after_last_copy_taken():
    catalog = make_catalog()
    borrowed = {}
    borrow_book(catalog, borrowed, "B2", "S1", BORROW_DATE)
    result = borrow_book(catalog, borrowed, "B2", "S2", BORROW_DATE)
    assert result == (False, "No copies available")


def test_all_copies_borrowed_returns_no_copies():
    catalog = make_catalog()
    borrowed = {}
    result = borrow_book(catalog, borrowed, "B3", "S1", BORROW_DATE)
    assert result == (False, "No copies available")


def test_no_copies_does_not_change_state():
    catalog = make_catalog()
    before = copy.deepcopy(catalog)
    borrowed = {}
    borrow_book(catalog, borrowed, "B3", "S1", BORROW_DATE)
    assert catalog == before
    assert borrowed == {}


def test_zero_copies_returns_no_copies():
    catalog = {"B0": {"copies": 0, "borrowed": 0}}
    borrowed = {}
    assert borrow_book(catalog, borrowed, "B0", "S1", BORROW_DATE) == (
        False,
        "No copies available",
    )


def test_borrowed_exceeds_copies_returns_no_copies():
    catalog = {"BX": {"copies": 1, "borrowed": 5}}
    borrowed = {}
    assert borrow_book(catalog, borrowed, "BX", "S1", BORROW_DATE) == (
        False,
        "No copies available",
    )
    assert catalog["BX"]["borrowed"] == 5


def test_multiple_copies_borrowed_until_exhausted():
    catalog = make_catalog()
    borrowed = {}
    results = [
        borrow_book(catalog, borrowed, "B1", f"S{i}", BORROW_DATE)[0]
        for i in range(4)
    ]
    assert results == [True, True, True, False]
    assert catalog["B1"]["borrowed"] == 3


# ---------- Edge cases: duplicates ----------

def test_student_cannot_borrow_same_book_twice():
    catalog = make_catalog()
    borrowed = {}
    borrow_book(catalog, borrowed, "B1", "S1", BORROW_DATE)
    result = borrow_book(catalog, borrowed, "B1", "S1", BORROW_DATE)
    assert result == (False, "Student already has this book")


def test_duplicate_borrow_does_not_change_state():
    catalog = make_catalog()
    borrowed = {}
    borrow_book(catalog, borrowed, "B1", "S1", BORROW_DATE)
    catalog_before = copy.deepcopy(catalog)
    borrowed_before = copy.deepcopy(borrowed)
    borrow_book(catalog, borrowed, "B1", "S1", BORROW_DATE)
    assert catalog == catalog_before
    assert borrowed == borrowed_before


def test_no_copies_checked_before_duplicate():
    catalog = {"B2": {"copies": 1, "borrowed": 1}}
    borrowed = {"S1": [{"book_id": "B2", "borrow_date": BORROW_DATE, "due_days": 14}]}
    result = borrow_book(catalog, borrowed, "B2", "S1", BORROW_DATE)
    assert result == (False, "No copies available")


def test_student_with_empty_list_can_borrow():
    catalog = make_catalog()
    borrowed = {"S1": []}
    assert borrow_book(catalog, borrowed, "B1", "S1", BORROW_DATE) == (
        True,
        "Book borrowed",
    )
    assert len(borrowed["S1"]) == 1


# ---------- Edge cases: missing book ----------

def test_unknown_book_returns_not_found():
    catalog = make_catalog()
    borrowed = {}
    result = borrow_book(catalog, borrowed, "NOPE", "S1", BORROW_DATE)
    assert result == (False, "Book not found")


def test_unknown_book_does_not_change_state():
    catalog = make_catalog()
    before = copy.deepcopy(catalog)
    borrowed = {}
    borrow_book(catalog, borrowed, "NOPE", "S1", BORROW_DATE)
    assert catalog == before
    assert borrowed == {}


def test_empty_catalog_returns_not_found():
    borrowed = {}
    assert borrow_book({}, borrowed, "B1", "S1", BORROW_DATE) == (
        False,
        "Book not found",
    )


def test_book_id_is_case_sensitive():
    catalog = make_catalog()
    borrowed = {}
    assert borrow_book(catalog, borrowed, "b1", "S1", BORROW_DATE) == (
        False,
        "Book not found",
    )


def test_integer_book_and_student_ids_work():
    catalog = {101: {"copies": 1, "borrowed": 0}}
    borrowed = {}
    assert borrow_book(catalog, borrowed, 101, 7, BORROW_DATE) == (
        True,
        "Book borrowed",
    )
    assert borrowed[7][0]["book_id"] == 101


# ---------- Return value shape ----------

def test_return_value_is_two_tuple_of_bool_and_str():
    catalog = make_catalog()
    borrowed = {}
    result = borrow_book(catalog, borrowed, "B1", "S1", BORROW_DATE)
    assert isinstance(result, tuple)
    assert len(result) == 2
    assert isinstance(result[0], bool)
    assert isinstance(result[1], str)


# ---------- Invalid inputs ----------

def test_none_catalog_raises_type_error():
    with pytest.raises(TypeError):
        borrow_book(None, {}, "B1", "S1", BORROW_DATE)


def test_none_borrowed_raises_type_error():
    with pytest.raises(TypeError):
        borrow_book(make_catalog(), None, "B1", "S1", BORROW_DATE)


def test_unhashable_book_id_raises_type_error():
    with pytest.raises(TypeError):
        borrow_book(make_catalog(), {}, ["B1"], "S1", BORROW_DATE)


def test_unhashable_student_id_raises_type_error():
    with pytest.raises(TypeError):
        borrow_book(make_catalog(), {}, "B1", ["S1"], BORROW_DATE)


def test_catalog_entry_missing_copies_raises_key_error():
    catalog = {"B1": {"borrowed": 0}}
    with pytest.raises(KeyError):
        borrow_book(catalog, {}, "B1", "S1", BORROW_DATE)


def test_catalog_entry_missing_borrowed_raises_key_error():
    catalog = {"B1": {"copies": 2}}
    with pytest.raises(KeyError):
        borrow_book(catalog, {}, "B1", "S1", BORROW_DATE)


def test_non_numeric_copies_raises_type_error():
    catalog = {"B1": {"copies": "3", "borrowed": 0}}
    with pytest.raises(TypeError):
        borrow_book(catalog, {}, "B1", "S1", BORROW_DATE)


def test_missing_required_arguments_raises_type_error():
    with pytest.raises(TypeError):
        borrow_book(make_catalog(), {}, "B1", "S1")


# ---------- Parametrized availability table ----------

@pytest.mark.parametrize(
    "copies, already_borrowed, expected",
    [
        (1, 0, (True, "Book borrowed")),
        (5, 4, (True, "Book borrowed")),
        (5, 5, (False, "No copies available")),
        (0, 0, (False, "No copies available")),
        (2, 3, (False, "No copies available")),
    ],
)
def test_availability_table(copies, already_borrowed, expected):
    catalog = {"B": {"copies": copies, "borrowed": already_borrowed}}
    assert borrow_book(catalog, {}, "B", "S1", BORROW_DATE) == expected
