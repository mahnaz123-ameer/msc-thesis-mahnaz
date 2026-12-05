import pytest
from library import add_copies


@pytest.fixture
def catalog():
    return {"B1": {"title": "Dune", "copies": 2, "borrowed": 1}}


def test_add_copies_success(catalog):
    assert add_copies(catalog, "B1", 3) == (True, "3 copies added")
    assert catalog["B1"]["copies"] == 5


def test_add_single_copy(catalog):
    assert add_copies(catalog, "B1", 1) == (True, "1 copies added")
    assert catalog["B1"]["copies"] == 3


def test_book_not_found(catalog):
    assert add_copies(catalog, "B9", 3) == (False, "Book not found")


def test_zero_copies_rejected(catalog):
    assert add_copies(catalog, "B1", 0) == (False, "Must add at least 1 copy")
    assert catalog["B1"]["copies"] == 2


def test_negative_copies_rejected(catalog):
    assert add_copies(catalog, "B1", -5) == (False, "Must add at least 1 copy")
    assert catalog["B1"]["copies"] == 2


def test_not_found_checked_before_amount(catalog):
    assert add_copies(catalog, "B9", -1) == (False, "Book not found")


def test_repeated_additions_accumulate(catalog):
    add_copies(catalog, "B1", 2)
    add_copies(catalog, "B1", 4)
    assert catalog["B1"]["copies"] == 8


def test_borrowed_unchanged(catalog):
    add_copies(catalog, "B1", 3)
    assert catalog["B1"]["borrowed"] == 1


def test_empty_catalog():
    assert add_copies({}, "B1", 1) == (False, "Book not found")


def test_large_number(catalog):
    assert add_copies(catalog, "B1", 10**6)[0] is True
    assert catalog["B1"]["copies"] == 10**6 + 2


def test_string_amount_raises_type_error(catalog):
    with pytest.raises(TypeError):
        add_copies(catalog, "B1", "3")


def test_none_amount_raises_type_error(catalog):
    with pytest.raises(TypeError):
        add_copies(catalog, "B1", None)


def test_missing_copies_key_raises_keyerror():
    with pytest.raises(KeyError):
        add_copies({"B1": {}}, "B1", 1)


def test_none_catalog_raises_type_error():
    with pytest.raises(TypeError):
        add_copies(None, "B1", 1)
