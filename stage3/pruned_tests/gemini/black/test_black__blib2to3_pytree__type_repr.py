import pytest
from blib2to3 import pygram
from blib2to3.pytree import type_repr


def test_type_repr_known_symbol():
    pygram.initialize(cache_dir=None, save=False)
    sym_num = pygram.python_symbols.file_input
    assert type_repr(sym_num) == "file_input"


def test_type_repr_unknown_number_returns_itself():
    assert type_repr(999999) == 999999


def test_type_repr_initializes_cache_when_empty(monkeypatch):
    monkeypatch.setattr("blib2to3.pytree._type_reprs", {})
    pygram.initialize(cache_dir=None, save=False)
    assert type_repr(pygram.python_symbols.expr) == "expr"
