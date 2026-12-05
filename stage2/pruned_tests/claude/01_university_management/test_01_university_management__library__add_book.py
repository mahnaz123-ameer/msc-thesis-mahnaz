import pytest
from library import add_book


def test_add_book_defaults():
    catalog = {}
    assert add_book(catalog, "B1", "Dune", "Herbert", "978-0") == (True, "Book added")
    assert catalog["B1"] == {
        "title": "Dune",
        "author": "Herbert",
        "isbn": "978-0",
        "copies": 1,
        "borrowed": 0,
        "category": "General",
    }


def test_add_book_custom_copies_and_category():
    catalog = {}
    add_book(catalog, "B2", "SICP", "Abelson", "123", copies=5, category="CS")
    assert catalog["B2"]["copies"] == 5
    assert catalog["B2"]["category"] == "CS"
    assert catalog["B2"]["borrowed"] == 0


def test_duplicate_id_rejected():
    catalog = {}
    add_book(catalog, "B1", "Dune", "Herbert", "978-0")
    assert add_book(catalog, "B1", "Other", "X", "111") == (False, "Book ID already exists")
    assert catalog["B1"]["title"] == "Dune"


def test_zero_copies_rejected():
    catalog = {}
    assert add_book(catalog, "B1", "T", "A", "I", copies=0) == (False, "Copies must be at least 1")
    assert catalog == {}


def test_negative_copies_rejected():
    catalog = {}
    assert add_book(catalog, "B1", "T", "A", "I", copies=-3) == (False, "Copies must be at least 1")
    assert "B1" not in catalog


def test_one_copy_boundary_accepted():
    catalog = {}
    assert add_book(catalog, "B1", "T", "A", "I", copies=1)[0] is True


def test_duplicate_checked_before_copies():
    catalog = {"B1": {}}
    assert add_book(catalog, "B1", "T", "A", "I", copies=0) == (False, "Book ID already exists")


def test_same_isbn_different_id_allowed():
    catalog = {}
    add_book(catalog, "B1", "T", "A", "SAME")
    assert add_book(catalog, "B2", "T", "A", "SAME") == (True, "Book added")
    assert len(catalog) == 2


def test_empty_strings_allowed():
    catalog = {}
    assert add_book(catalog, "", "", "", "")[0] is True
    assert catalog[""]["title"] == ""


def test_existing_entries_preserved():
    catalog = {"B0": {"title": "Old"}}
    add_book(catalog, "B1", "New", "A", "I")
    assert catalog["B0"] == {"title": "Old"}


def test_none_copies_raises_type_error():
    with pytest.raises(TypeError):
        add_book({}, "B1", "T", "A", "I", copies=None)


def test_string_copies_raises_type_error():
    with pytest.raises(TypeError):
        add_book({}, "B1", "T", "A", "I", copies="2")


def test_none_catalog_raises_type_error():
    with pytest.raises(TypeError):
        add_book(None, "B1", "T", "A", "I")


def test_missing_required_args_raises_type_error():
    with pytest.raises(TypeError):
        add_book({}, "B1", "T")
