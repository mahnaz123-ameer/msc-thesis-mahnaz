import pytest
from library import has_exceeded_borrow_limit


@pytest.fixture
def borrowed():
    return {
        "S1": ["B1", "B2"],
        "S2": ["B1", "B2", "B3", "B4"],
        "S3": ["B1", "B2", "B3", "B4", "B5"],
        "S4": ["B1", "B2", "B3", "B4", "B5", "B6"],
        "S5": [],
    }


def test_below_default_limit(borrowed):
    assert has_exceeded_borrow_limit(borrowed, "S1") is False


def test_one_below_default_limit(borrowed):
    assert has_exceeded_borrow_limit(borrowed, "S2") is False


def test_at_default_limit_counts_as_exceeded(borrowed):
    assert has_exceeded_borrow_limit(borrowed, "S3") is True


def test_above_default_limit(borrowed):
    assert has_exceeded_borrow_limit(borrowed, "S4") is True


def test_no_books_borrowed(borrowed):
    assert has_exceeded_borrow_limit(borrowed, "S5") is False


def test_unknown_student(borrowed):
    assert has_exceeded_borrow_limit(borrowed, "S99") is False


def test_empty_borrowed_dict():
    assert has_exceeded_borrow_limit({}, "S1") is False


def test_custom_limit_reached(borrowed):
    assert has_exceeded_borrow_limit(borrowed, "S1", max_books=2) is True


def test_custom_limit_not_reached(borrowed):
    assert has_exceeded_borrow_limit(borrowed, "S2", max_books=10) is False


def test_zero_limit_always_true(borrowed):
    assert has_exceeded_borrow_limit(borrowed, "S5", max_books=0) is True
    assert has_exceeded_borrow_limit(borrowed, "S99", max_books=0) is True


def test_invalid_max_books_type_raises(borrowed):
    with pytest.raises(TypeError):
        has_exceeded_borrow_limit(borrowed, "S1", max_books="5")


def test_none_borrowed_raises():
    with pytest.raises(AttributeError):
        has_exceeded_borrow_limit(None, "S1")
