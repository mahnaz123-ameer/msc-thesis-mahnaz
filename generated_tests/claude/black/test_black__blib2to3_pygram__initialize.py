import pytest

import blib2to3.pygram as pygram
from blib2to3.pygram import initialize


@pytest.fixture
def init(tmp_path):
    initialize(cache_dir=str(tmp_path), save=False)
    return pygram


def test_returns_none(tmp_path):
    assert initialize(cache_dir=str(tmp_path), save=False) is None


def test_sets_python_grammar(init):
    assert init.python_grammar is not None
    assert init.python_grammar.version == (3, 0)


def test_print_and_exec_not_keywords(init):
    assert "print" not in init.python_grammar.keywords
    assert "exec" not in init.python_grammar.keywords


def test_base_grammar_has_no_soft_keywords(init):
    assert not init.python_grammar.soft_keywords


def test_async_keywords_grammar(init):
    g = init.python_grammar_async_keywords
    assert g.async_keywords is True
    assert g.version == (3, 7)
    assert g is not init.python_grammar


def test_soft_keywords_grammar(init):
    g = init.python_grammar_soft_keywords
    assert g.version == (3, 10)
    assert g.async_keywords is True
    assert "match" in g.soft_keywords
    assert "case" in g.soft_keywords


def test_python_symbols_set(init):
    syms = init.python_symbols
    assert isinstance(syms.file_input, int)
    assert syms.file_input >= 256
    assert isinstance(syms.funcdef, int)


def test_pattern_grammar_and_symbols(init):
    assert init.pattern_grammar is not None
    assert isinstance(init.pattern_symbols.Matcher, int)


def test_grammars_are_independent_copies(init):
    assert init.python_grammar.async_keywords is not True or init.python_grammar is not init.python_grammar_async_keywords
    assert init.python_grammar_async_keywords is not init.python_grammar_soft_keywords


def test_reinitialize_is_safe(tmp_path):
    initialize(cache_dir=str(tmp_path), save=False)
    first = pygram.python_symbols.file_input
    initialize(cache_dir=str(tmp_path), save=False)
    assert pygram.python_symbols.file_input == first


def test_default_cache_dir_none(monkeypatch):
    initialize(save=False)
    assert pygram.python_grammar is not None


def test_save_writes_cache_to_dir(tmp_path):
    initialize(cache_dir=str(tmp_path), save=True)
    assert pygram.python_grammar is not None


def test_cache_dir_accepts_pathlike(tmp_path):
    initialize(cache_dir=tmp_path, save=False)
    assert pygram.python_grammar_soft_keywords.version == (3, 10)


def test_save_must_be_keyword(tmp_path):
    with pytest.raises(TypeError):
        initialize(str(tmp_path), False)
