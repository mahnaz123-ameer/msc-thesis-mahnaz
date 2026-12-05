import pytest
from library import get_borrowed_books


@pytest.fixture
def borrowed():
    return {
        "S1": ["B1", "B2"],
        "S2": [],
    }


def test_returns_borrowed_list(borrowed):
    assert get_borrowed_books(borrowed, "S1") == ["B1", "B2"]


def test_returns_same_list_object(borrowed):
    assert get_borrowed_books(borrowed, "S1") is borrowed["S1"]


def test_student_with_no_books(borrowed):
    assert get_borrowed_books(borrowed, "S2") == []


def test_unknown_student_returns_empty_list(borrowed):
    result = get_borrowed_books(borrowed, "S99")
    assert result == []
    assert isinstance(result, list)


def test_unknown_student_not_added(borrowed):
    get_borrowed_books(borrowed, "S99")
    assert "S99" not in borrowed


def test_empty_borrowed_dict():
    assert get_borrowed_books({}, "S1") == []


def test_none_student_id_returns_empty_list(borrowed):
    assert get_borrowed_books(borrowed, None) == []


def test_preserves_order():
    assert get_borrowed_books({"S1": ["B3", "B1", "B2"]}, "S1") == ["B3", "B1", "B2"]


def test_none_borrowed_raises():
    with pytest.raises(AttributeError):
        get_borrowed_books(None, "S1")


def test_unhashable_student_id_raises(borrowed):
    with pytest.raises(TypeError):
        get_borrowed_books(borrowed, ["S1"])
