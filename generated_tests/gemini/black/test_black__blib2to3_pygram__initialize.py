import pytest
import blib2to3.pygram as pygram
from blib2to3.pygram import initialize


def test_initialize_sets_grammars_and_symbols():
    initialize(cache_dir=None, save=False)
    assert pygram.python_grammar is not None
    assert pygram.python_grammar.version == (3, 0)
    assert "print" not in pygram.python_grammar.keywords
    assert "exec" not in pygram.python_grammar.keywords
    assert pygram.python_grammar_async_keywords.version == (3, 7)
    assert pygram.python_grammar_async_keywords.async_keywords is True
    assert pygram.python_grammar_soft_keywords.version == (3, 10)
    assert pygram.python_symbols is not None
    assert pygram.pattern_grammar is not None
    assert pygram.pattern_symbols is not None


def test_initialize_with_tmp_cache_dir(tmp_path):
    initialize(cache_dir=tmp_path, save=True)
    assert pygram.python_grammar is not None
