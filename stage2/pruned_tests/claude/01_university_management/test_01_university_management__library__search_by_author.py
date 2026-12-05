import pytest
from library import search_by_author


@pytest.fixture
def catalog():
    return {
        "B1": {"title": "Python Basics", "author": "John Smith", "category": "Programming"},
        "B2": {"title": "Data Science", "author": "Jane Doe", "category": "Science"},
        "B3": {"title": "Advanced Python", "author": "john smithson", "category": "Programming"},
        "B4": {"title": "History of Art", "author": "Alice Brown", "category": "Arts"},
    }


def test_exact_author_match(catalog):
    result = search_by_author(catalog, "Jane Doe")
    assert result == {"B2": catalog["B2"]}


def test_partial_match_returns_multiple(catalog):
    result = search_by_author(catalog, "smith")
    assert set(result) == {"B1", "B3"}


def test_case_insensitive(catalog):
    result = search_by_author(catalog, "ALICE")
    assert set(result) == {"B4"}


def test_no_match_returns_empty(catalog):
    assert search_by_author(catalog, "Tolkien") == {}


def test_empty_string_matches_all(catalog):
    result = search_by_author(catalog, "")
    assert result == catalog


def test_empty_catalog():
    assert search_by_author({}, "anyone") == {}


def test_returns_same_info_objects(catalog):
    result = search_by_author(catalog, "doe")
    assert result["B2"] is catalog["B2"]


def test_does_not_modify_catalog(catalog):
    before = dict(catalog)
    search_by_author(catalog, "john")
    assert catalog == before


def test_returns_dict_type(catalog):
    assert isinstance(search_by_author(catalog, "x"), dict)


def test_whitespace_in_query(catalog):
    result = search_by_author(catalog, "n s")
    assert set(result) == {"B1", "B3"}


def test_none_author_raises(catalog):
    with pytest.raises(AttributeError):
        search_by_author(catalog, None)


def test_integer_author_raises(catalog):
    with pytest.raises(AttributeError):
        search_by_author(catalog, 123)


def test_missing_author_key_raises():
    bad = {"B1": {"title": "No Author"}}
    with pytest.raises(KeyError):
        search_by_author(bad, "x")


def test_none_catalog_raises():
    with pytest.raises(AttributeError):
        search_by_author(None, "x")
