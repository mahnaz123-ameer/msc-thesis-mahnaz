import pytest

from black.parsing import get_grammars


def test_empty_target_versions_returns_all_grammars():
    grammars = get_grammars(set())

    assert grammars == [
        pytest.importorskip("black").parsing.pygram.python_grammar_async_keywords,
        pytest.importorskip("black").parsing.pygram.python_grammar,
        pytest.importorskip("black").parsing.pygram.python_grammar_soft_keywords,
    ]


def test_python_37_returns_async_keywords_grammar():
    from black.mode import TargetVersion

    grammars = get_grammars({TargetVersion.PY37})

    assert len(grammars) == 1
    assert grammars[0] is pytest.importorskip("black.parsing").pygram.python_grammar_async_keywords


def test_python_38_returns_async_keywords_grammar():
    from black.mode import TargetVersion

    grammars = get_grammars({TargetVersion.PY38})

    assert len(grammars) == 1
    assert grammars[0] is pytest.importorskip("black.parsing").pygram.python_grammar_async_keywords


def test_python_39_returns_async_keywords_grammar():
    from black.mode import TargetVersion

    grammars = get_grammars({TargetVersion.PY39})

    assert len(grammars) == 1
    assert grammars[0] is pytest.importorskip("black.parsing").pygram.python_grammar_async_keywords


def test_python_36_returns_python_grammar():
    from black.mode import TargetVersion

    grammars = get_grammars({TargetVersion.PY36})

    assert len(grammars) == 1
    assert grammars[0] is pytest.importorskip("black.parsing").pygram.python_grammar


def test_python_37_and_python_310_return_async_and_soft_keyword_grammars():
    from black.mode import TargetVersion

    grammars = get_grammars({TargetVersion.PY37, TargetVersion.PY310})

    assert grammars == [
        pytest.importorskip("black.parsing").pygram.python_grammar_soft_keywords
    ]


def test_python_310_returns_soft_keywords_grammar():
    from black.mode import TargetVersion

    grammars = get_grammars({TargetVersion.PY310})

    assert len(grammars) == 1
    assert grammars[0] is pytest.importorskip("black.parsing").pygram.python_grammar_soft_keywords


def test_python_311_returns_soft_keywords_grammar():
    from black.mode import TargetVersion

    grammars = get_grammars({TargetVersion.PY311})

    assert len(grammars) == 1
    assert grammars[0] is pytest.importorskip("black.parsing").pygram.python_grammar_soft_keywords


def test_python_312_returns_soft_keywords_grammar():
    from black.mode import TargetVersion

    grammars = get_grammars({TargetVersion.PY312})

    assert len(grammars) == 1
    assert grammars[0] is pytest.importorskip("black.parsing").pygram.python_grammar_soft_keywords


def test_multiple_versions_with_same_grammar_do_not_duplicate_grammars():
    from black.mode import TargetVersion

    grammars = get_grammars({TargetVersion.PY37, TargetVersion.PY38, TargetVersion.PY39})

    assert len(grammars) == 1
    assert grammars[0] is pytest.importorskip("black.parsing").pygram.python_grammar_async_keywords


def test_multiple_modern_versions_return_one_soft_keywords_grammar():
    from black.mode import TargetVersion

    grammars = get_grammars({TargetVersion.PY310, TargetVersion.PY311, TargetVersion.PY312})

    assert len(grammars) == 1
    assert grammars[0] is pytest.importorskip("black.parsing").pygram.python_grammar_soft_keywords


def test_mixed_versions_return_appropriate_grammars():
    from black.mode import TargetVersion

    grammars = get_grammars({TargetVersion.PY36, TargetVersion.PY310})

    assert grammars == [
        pytest.importorskip("black.parsing").pygram.python_grammar,
        pytest.importorskip("black.parsing").pygram.python_grammar_soft_keywords,
    ]


def test_result_is_always_a_list():
    from black.mode import TargetVersion

    assert isinstance(get_grammars(set()), list)
    assert isinstance(get_grammars({TargetVersion.PY310}), list)


def test_invalid_none_input_raises_type_error():
    with pytest.raises(TypeError):
        get_grammars(None)


def test_invalid_list_input_raises_type_error():
    with pytest.raises(TypeError):
        get_grammars([1, 2, 3])


def test_invalid_string_input_raises_type_error():
    with pytest.raises(TypeError):
        get_grammars("PY310")


def test_invalid_target_version_raises_key_error():
    with pytest.raises((KeyError, TypeError)):
        get_grammars({"INVALID_VERSION"})
