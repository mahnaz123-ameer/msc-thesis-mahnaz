import pytest
from library import return_book


@pytest.fixture
def catalog():
    return {
        "B1": {"title": "Dune", "copies": 2, "borrowed": 1},
        "B2": {"title": "SICP", "copies": 1, "borrowed": 1},
        "B3": {"title": "TAOCP", "copies": 1, "borrowed": 0},
    }


@pytest.fixture
def borrowed():
    return {
        "S1": [
            {"book_id": "B1", "due_date": "2024-05-01"},
            {"book_id": "B2", "due_date": "2024-05-10"},
        ],
        "S2": [],
    }


def test_return_success(catalog, borrowed):
    assert return_book(catalog, borrowed, "B1", "S1") == (True, "Book returned")
    assert catalog["B1"]["borrowed"] == 0
    assert borrowed["S1"] == [{"book_id": "B2", "due_date": "2024-05-10"}]


def test_book_not_found(catalog, borrowed):
    assert return_book(catalog, borrowed, "B9", "S1") == (False, "Book not found")


def test_no_borrow_record_for_student(catalog, borrowed):
    assert return_book(catalog, borrowed, "B1", "S9") == (False, "No borrow record found")


def test_student_has_not_borrowed_this_book(catalog, borrowed):
    assert return_book(catalog, borrowed, "B3", "S1") == (False, "Student has not borrowed this book")
    assert catalog["B3"]["borrowed"] == 0
    assert len(borrowed["S1"]) == 2


def test_student_with_empty_list(catalog, borrowed):
    assert return_book(catalog, borrowed, "B1", "S2") == (False, "Student has not borrowed this book")


def test_return_twice_fails_second_time(catalog, borrowed):
    return_book(catalog, borrowed, "B1", "S1")
    assert return_book(catalog, borrowed, "B1", "S1") == (False, "Student has not borrowed this book")
    assert catalog["B1"]["borrowed"] == 0


def test_return_all_books(catalog, borrowed):
    return_book(catalog, borrowed, "B1", "S1")
    return_book(catalog, borrowed, "B2", "S1")
    assert borrowed["S1"] == []
    assert "S1" in borrowed


def test_duplicate_borrow_records_only_one_removed(catalog):
    catalog["B1"]["borrowed"] = 2
    borrowed = {"S1": [{"book_id": "B1", "n": 1}, {"book_id": "B1", "n": 2}]}
    assert return_book(catalog, borrowed, "B1", "S1")[0] is True
    assert borrowed["S1"] == [{"book_id": "B1", "n": 2}]
    assert catalog["B1"]["borrowed"] == 1


def test_book_check_before_student_check(catalog):
    assert return_book(catalog, {}, "B9", "S9") == (False, "Book not found")


def test_empty_borrowed_dict(catalog):
    assert return_book(catalog, {}, "B1", "S1") == (False, "No borrow record found")


def test_other_students_unaffected(catalog, borrowed):
    borrowed["S3"] = [{"book_id": "B1"}]
    return_book(catalog, borrowed, "B1", "S1")
    assert borrowed["S3"] == [{"book_id": "B1"}]


def test_record_missing_book_id_key_raises_keyerror(catalog):
    with pytest.raises(KeyError):
        return_book(catalog, {"S1": [{"id": "B1"}]}, "B1", "S1")


def test_none_catalog_raises_type_error(borrowed):
    with pytest.raises(TypeError):
        return_book(None, borrowed, "B1", "S1")


def test_none_borrowed_raises_type_error(catalog):
    with pytest.raises(TypeError):
        return_book(catalog, None, "B1", "S1")
