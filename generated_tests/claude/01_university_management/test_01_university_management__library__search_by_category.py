import pytest
from library import search_by_category


@pytest.fixture
def catalog():
    return {
        "B1": {"title": "Python Basics", "author": "John Smith", "category": "Programming"},
        "B2": {"title": "Data Science", "author": "Jane Doe", "category": "Science"},
        "B3": {"title": "Advanced Python", "author": "Bob Lee", "category": "programming"},
        "B4": {"title": "History of Art", "author": "Alice Brown", "category": "Arts"},
    }


def test_single_match(catalog):
    assert search_by_category(catalog, "Science") == {"B2": catalog["B2"]}


def test_multiple_matches_case_insensitive(catalog):
    result = search_by_category(catalog, "PROGRAMMING")
    assert set(result) == {"B1", "B3"}


def test_lowercase_query(catalog):
    assert set(search_by_category(catalog, "arts")) == {"B4"}


def test_partial_category_does_not_match(catalog):
    assert search_by_category(catalog, "Program") == {}


def test_no_match(catalog):
    assert search_by_category(catalog, "Fiction") == {}


def test_empty_category_string(catalog):
    assert search_by_category(catalog, "") == {}


def test_empty_catalog():
    assert search_by_category({}, "Science") == {}


def test_whitespace_not_stripped(catalog):
    assert search_by_category(catalog, " Science ") == {}


def test_does_not_modify_catalog(catalog):
    before = dict(catalog)
    search_by_category(catalog, "Science")
    assert catalog == before


def test_result_values_are_same_objects(catalog):
    result = search_by_category(catalog, "science")
    assert result["B2"] is catalog["B2"]


def test_none_category_raises(catalog):
    with pytest.raises(AttributeError):
        search_by_category(catalog, None)


def test_missing_category_key_raises():
    with pytest.raises(KeyError):
        search_by_category({"B1": {"title": "x"}}, "Science")


def test_non_dict_catalog_raises():
    with pytest.raises(AttributeError):
        search_by_category([1, 2], "Science")
