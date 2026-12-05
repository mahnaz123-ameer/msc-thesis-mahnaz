from rich.__main__ import make_test_card
from rich.table import Table


def test_make_test_card_returns_table():
    """Test that make_test_card returns a Table instance."""
    card = make_test_card()
    assert isinstance(card, Table)


def test_make_test_card_title():
    """Test that the returned table has the correct title."""
    card = make_test_card()
    assert card.title == "Rich features"


def test_make_test_card_columns():
    """Test that the returned table contains the expected columns."""
    card = make_test_card()
    # Check that columns were added (the grid table usually has 2 columns)
    assert len(card.columns) == 2
    assert card.columns[0].header == "Feature"
    assert card.columns[1].header == "Demonstration"


def test_make_test_card_rows_present():
    """Test that rows are populated into the test card table."""
    card = make_test_card()
    # Ensure there are multiple rows demonstrating different features
    assert len(card.rows) > 0
