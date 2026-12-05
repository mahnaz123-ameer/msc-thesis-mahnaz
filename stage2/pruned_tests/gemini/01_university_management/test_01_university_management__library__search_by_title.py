import pytest
from library import search_by_title


@pytest.fixture
def sample_catalog():
    return {
        "b1": {"title": "Python Programming", "author": "Alice"},
        "b2": {"title": "Advanced Python", "author": "Bob"},
        "b3": {"title": "Data Science Basics", "author": "Charlie"},
        "b4": {"title": "introduction to algorithms", "author": "Diana"},
    }


def test_search_exact_match(sample_catalog):
    result = search_by_title(sample_catalog, "Python")
    assert result == {
        "b1": {"title": "Python Programming", "author": "Alice"},
        "b2": {"title": "Advanced Python", "author": "Bob"},
    }


def test_search_case_insensitive(sample_catalog):
    result = search_by_title(sample_catalog, "python")
    assert result == {
        "b1": {"title": "Python Programming", "author": "Alice"},
        "b2": {"title": "Advanced Python", "author": "Bob"},
    }

    result_upper = search_by_title(sample_catalog, "PYTHON")
    assert result_upper == {
        "b1": {"title": "Python Programming", "author": "Alice"},
        "b2": {"title": "Advanced Python", "author": "Bob"},
    }


def test_search_partial_match(sample_catalog):
    result = search_by_title(sample_catalog, "Science")
    assert result == {
        "b3": {"title": "Data Science Basics", "author": "Charlie"},
    }


def test_search_matching_lowercase_title_in_catalog(sample_catalog):
    result = search_by_title(sample_catalog, "algorithms")
    assert result == {
        "b4": {"title": "introduction to algorithms", "author": "Diana"},
    }


def test_search_no_match(sample_catalog):
    result = search_by_title(sample_catalog, "NonexistentBook")
    assert result == {}


def test_search_empty_keyword(sample_catalog):
    # An empty string is in every string, so it should return all books
    result = search_by_title(sample_catalog, "")
    assert result == sample_catalog


def test_search_empty_catalog():
    catalog = {}
    result = search_by_title(catalog, "Python")
    assert result == {}


def test_search_invalid_keyword_type(sample_catalog):
    # Depending on implementation, passing a non-string might raise AttributeError.
    # Here, keyword.lower() will raise AttributeError for non-string types like int.
    with pytest.raises(AttributeError):
        search_by_title(sample_catalog, 123)
