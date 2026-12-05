import pytest

from blib2to3.pytree import type_repr
from blib2to3 import pygram
from blib2to3.pgen2 import token


def _syms():
    if not hasattr(pygram, "python_symbols"):
        pygram.initialize(cache_dir=None)
    return pygram.python_symbols


def test_symbol_file_input():
    syms = _syms()
    assert type_repr(syms.file_input) == "file_input"


@pytest.mark.parametrize("name", ["funcdef", "classdef", "atom", "power", "arglist", "expr_stmt"])
def test_known_symbols(name):
    syms = _syms()
    assert type_repr(getattr(syms, name)) == name


def test_token_number_returned_as_int():
    assert type_repr(token.NAME) == token.NAME


def test_unknown_number_returned_as_is():
    assert type_repr(99999) == 99999


def test_negative_number_returned_as_is():
    assert type_repr(-1) == -1


def test_repeated_calls_consistent():
    syms = _syms()
    assert type_repr(syms.funcdef) == type_repr(syms.funcdef)


def test_return_type_str_for_symbols():
    syms = _syms()
    assert isinstance(type_repr(syms.file_input), str)


def test_all_symbols_map_to_names():
    syms = _syms()
    for name in dir(syms):
        val = getattr(syms, name)
        if type(val) == int:
            assert type_repr(val) == name


def test_zero_returns_zero():
    assert type_repr(0) == 0
