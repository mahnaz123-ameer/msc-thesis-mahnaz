import pytest
from library import get_most_borrowed_books


@pytest.fixture
def catalog():
    return {
        "B1": {"title": "A", "copies": 10, "borrowed": 3},
        "B2": {"title": "B", "copies": 10, "borrowed": 9},
        "B3": {"title": "C", "copies": 10, "borrowed": 1},
        "B4": {"title": "D", "copies": 10, "borrowed": 7},
        "B5": {"title": "E", "copies": 10, "borrowed": 5},
        "B6": {"title": "F", "copies": 10, "borrowed": 0},
    }


def test_default_top_five(catalog):
    result = get_most_borrowed_books(catalog)
    assert [book_id for book_id, _ in result] == ["B2", "B4", "B5", "B1", "B3"]


def test_returns_id_info_tuples(catalog):
    result = get_most_borrowed_books(catalog, top_n=1)
    assert result == [("B2", catalog["B2"])]


def test_custom_top_n(catalog):
    result = get_most_borrowed_books(catalog, top_n=2)
    assert [book_id for book_id, _ in result] == ["B2", "B4"]


def test_top_n_larger_than_catalog(catalog):
    result = get_most_borrowed_books(catalog, top_n=100)
    assert len(result) == 6
    assert result[-1][0] == "B6"


def test_top_n_zero_returns_empty(catalog):
    assert get_most_borrowed_books(catalog, top_n=0) == []


def test_sorted_descending(catalog):
    counts = [info["borrowed"] for _, info in get_most_borrowed_books(catalog, top_n=6)]
    assert counts == sorted(counts, reverse=True)


def test_ties_keep_insertion_order():
    catalog = {
        "X": {"copies": 2, "borrowed": 1},
        "Y": {"copies": 2, "borrowed": 1},
        "Z": {"copies": 2, "borrowed": 2},
    }
    assert [b for b, _ in get_most_borrowed_books(catalog)] == ["Z", "X", "Y"]


def test_empty_catalog_returns_empty_list():
    assert get_most_borrowed_books({}) == []


def test_does_not_modify_catalog(catalog):
    before = dict(catalog)
    get_most_borrowed_books(catalog)
    assert catalog == before


def test_missing_borrowed_key_raises():
    with pytest.raises(KeyError):
        get_most_borrowed_books({"B1": {"copies": 1}, "B2": {"copies": 2}})


def test_invalid_top_n_type_raises(catalog):
    with pytest.raises(TypeError):
        get_most_borrowed_books(catalog, top_n="3")


def test_none_catalog_raises():
    with pytest.raises(AttributeError):
        get_most_borrowed_books(None)
