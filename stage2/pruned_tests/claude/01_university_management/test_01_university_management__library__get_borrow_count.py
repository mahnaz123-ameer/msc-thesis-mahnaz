import pytest
from library import get_borrow_count


@pytest.fixture
def borrowed():
    return {
        "S1": ["B1", "B2", "B3"],
        "S2": ["B4"],
        "S3": [],
    }


def test_multiple_books(borrowed):
    assert get_borrow_count(borrowed, "S1") == 3


def test_single_book(borrowed):
    assert get_borrow_count(borrowed, "S2") == 1


def test_student_with_empty_list(borrowed):
    assert get_borrow_count(borrowed, "S3") == 0


def test_unknown_student_returns_zero(borrowed):
    assert get_borrow_count(borrowed, "S99") == 0


def test_empty_borrowed_dict():
    assert get_borrow_count({}, "S1") == 0


def test_none_student_id_returns_zero(borrowed):
    assert get_borrow_count(borrowed, None) == 0


def test_duplicate_books_counted():
    assert get_borrow_count({"S1": ["B1", "B1"]}, "S1") == 2


def test_does_not_modify_borrowed(borrowed):
    get_borrow_count(borrowed, "S99")
    assert "S99" not in borrowed


def test_non_sized_value_raises():
    with pytest.raises(TypeError):
        get_borrow_count({"S1": 5}, "S1")


def test_none_borrowed_raises():
    with pytest.raises(AttributeError):
        get_borrow_count(None, "S1")
