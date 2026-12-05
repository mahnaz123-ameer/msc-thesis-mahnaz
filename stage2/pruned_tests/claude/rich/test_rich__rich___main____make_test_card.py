import io

import pytest

from rich.__main__ import make_test_card
from rich.console import Console
from rich.table import Table


def test_returns_table():
    assert isinstance(make_test_card(), Table)


def test_title():
    assert make_test_card().title == "Rich features"


def test_has_two_columns():
    table = make_test_card()
    assert len(table.columns) == 2
    assert table.columns[0].header == "Feature"
    assert table.columns[1].header == "Demonstration"


def test_feature_column_styling():
    column = make_test_card().columns[0]
    assert column.no_wrap is True
    assert column.justify == "center"
    assert column.style == "bold red"


def test_row_count():
    assert make_test_card().row_count == 9


def test_feature_names():
    cells = list(make_test_card().columns[0].cells)
    assert cells[0] == "Colors"
    assert cells[1] == "Styles"
    assert cells[2] == "Text"
    assert "Markup" in cells
    assert "Tables" in cells
    assert "Markdown" in cells
    assert cells[-1] == "+more!"


def test_each_call_returns_new_table():
    assert make_test_card() is not make_test_card()


def test_renders_without_error():
    buffer = io.StringIO()
    console = Console(file=buffer, width=120)
    console.print(make_test_card())
    output = buffer.getvalue()
    assert "Rich features" in output
    assert "Colors" in output
    assert "Markdown" in output


def test_renders_on_narrow_console():
    buffer = io.StringIO()
    Console(file=buffer, width=40).print(make_test_card())
    assert buffer.getvalue()


def test_arguments_raise_type_error():
    with pytest.raises(TypeError):
        make_test_card("unexpected")
