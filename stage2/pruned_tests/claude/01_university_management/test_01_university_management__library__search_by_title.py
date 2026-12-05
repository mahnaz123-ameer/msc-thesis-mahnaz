import pytest
from library import search_by_title


@pytest.fixture
def catalog():
    return {
        "B1": {"title": "Python Basics", "author": "John Smith", "category": "Programming"},
        "B2": {"title": "Data Science", "author": "Jane Doe", "category": "Science"},
        "B3": {"title": "Advanced PYTHON", "author": "Bob Lee", "category": "Programming"},
        "B4": {"title": "History of Art", "author": "Alice Brown", "category": "Arts"},
    }


def test_keyword_matches_multiple(catalog):
    assert set(search_by_title(catalog, "python")) == {"B1", "B3"}


def test_case_insensitive(catalog):
    assert set(search_by_title(catalog, "DATA")) == {"B2"}


def test_full_title_match(catalog):
    assert search_by_title(catalog, "History of Art") == {"B4": catalog["B4"]}


def test_substring_in_middle(catalog):
    assert set(search_by_title(catalog, "story")) == {"B4"}


def test_no_match(catalog):
    assert search_by_title(catalog, "Chemistry") == {}


def test_empty_keyword_matches_all(catalog):
    assert search_by_title(catalog, "") == catalog


def test_empty_catalog():
    assert search_by_title({}, "python") == {}


def test_does_not_modify_catalog(catalog):
    before = dict(catalog)
    search_by_title(catalog, "python")
    assert catalog == before


def test_single_character_keyword(catalog):
    result = search_by_title(catalog, "z")
    assert result == {}


def test_none_keyword_raises(catalog):
    with pytest.raises(AttributeError):
        search_by_title(catalog, None)


def test_int_keyword_raises(catalog):
    with pytest.raises(AttributeError):
        search_by_title(catalog, 5)


def test_missing_title_key_raises():
    with pytest.raises(KeyError):
        search_by_title({"B1": {"author": "x"}}, "a")
