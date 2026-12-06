from unittest.mock import patch
import pytest

from black.mode import TargetVersion
from black.parsing import get_grammars


def test_get_grammars_empty_target_versions_returns_all_grammars():
    fake_async_kw = object()
    fake_base = object()
    fake_soft_kw = object()

    with (
        patch("black.parsing.pygram.python_grammar_async_keywords", fake_async_kw),
        patch("black.parsing.pygram.python_grammar", fake_base),
        patch("black.parsing.pygram.python_grammar_soft_keywords", fake_soft_kw),
    ):
        result = get_grammars(set())

    assert result == [fake_async_kw, fake_base, fake_soft_kw]


def test_get_grammars_py37_style_target_version():
    fake_async_kw = object()
    fake_base = object()
    fake_soft_kw = object()

    py37 = next((v for v in TargetVersion if v.name == "PY37"), None)
    if py37 is None:
        pytest.skip("TargetVersion.PY37 not present in this Black version")

    with (
        patch("black.parsing.pygram.python_grammar_async_keywords", fake_async_kw),
        patch("black.parsing.pygram.python_grammar", fake_base),
        patch("black.parsing.pygram.python_grammar_soft_keywords", fake_soft_kw),
    ):
        result = get_grammars({py37})

    assert fake_async_kw in result
    assert fake_soft_kw not in result


def test_get_grammars_modern_python_with_pattern_matching():
    fake_async_kw = object()
    fake_base = object()
    fake_soft_kw = object()

    modern = next(
        (v for v in TargetVersion if v.name in {"PY310", "PY311", "PY312", "PY313"}),
        None,
    )
    if modern is None:
        pytest.skip("No modern Python TargetVersion with pattern matching found")

    with (
        patch("black.parsing.pygram.python_grammar_async_keywords", fake_async_kw),
        patch("black.parsing.pygram.python_grammar", fake_base),
        patch("black.parsing.pygram.python_grammar_soft_keywords", fake_soft_kw),
    ):
        result = get_grammars({modern})

    assert fake_soft_kw in result
    assert fake_base not in result


def test_get_grammars_multiple_target_versions():
    fake_async_kw = object()
    fake_base = object()
    fake_soft_kw = object()

    versions = set(TargetVersion)
    with (
        patch("black.parsing.pygram.python_grammar_async_keywords", fake_async_kw),
        patch("black.parsing.pygram.python_grammar", fake_base),
        patch("black.parsing.pygram.python_grammar_soft_keywords", fake_soft_kw),
    ):
        result = get_grammars(versions)

    assert len(result) >= 1
    assert all(item is not None for item in result)


def test_get_grammars_invalid_target_version_raises_key_error():
    with pytest.raises(KeyError):
        get_grammars({"not_a_real_target_version"})  # type: ignore[arg-type]


def test_get_grammars_invalid_input_type_raises_type_error():
    with pytest.raises(TypeError):
        get_grammars(None)  # type: ignore[arg-type]
