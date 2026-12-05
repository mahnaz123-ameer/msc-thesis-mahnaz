import pytest

from black.files import infer_target_version
from black.mode import TargetVersion


def _pp(req):
    return {"project": {"requires-python": req}}


def test_empty_dict_returns_none():
    assert infer_target_version({}) is None


def test_project_without_requires_python_returns_none():
    assert infer_target_version({"project": {"name": "x"}}) is None


def test_other_sections_ignored():
    assert infer_target_version({"tool": {"black": {}}}) is None


def test_greater_equal_includes_minimum_and_later():
    result = infer_target_version(_pp(">=3.9"))
    assert result is not None
    assert TargetVersion.PY39 in result
    assert TargetVersion.PY310 in result
    assert TargetVersion.PY38 not in result


def test_greater_equal_includes_all_later_versions():
    result = infer_target_version(_pp(">=3.8"))
    expected = [v for v in TargetVersion if v.value >= TargetVersion.PY38.value]
    assert result == expected


def test_exact_version():
    assert infer_target_version(_pp("==3.10")) == [TargetVersion.PY310]


def test_bare_version():
    result = infer_target_version(_pp("3.11"))
    assert result == [TargetVersion.PY311]


def test_range_specifier():
    result = infer_target_version(_pp(">=3.8,<3.11"))
    assert result == [TargetVersion.PY38, TargetVersion.PY39, TargetVersion.PY310]


def test_compatible_release():
    result = infer_target_version(_pp("~=3.9"))
    assert TargetVersion.PY39 in result
    assert TargetVersion.PY38 not in result


def test_wildcard_version():
    result = infer_target_version(_pp("==3.10.*"))
    assert result == [TargetVersion.PY310]


def test_not_equal_excludes():
    result = infer_target_version(_pp(">=3.8,!=3.9.*"))
    assert TargetVersion.PY39 not in result
    assert TargetVersion.PY38 in result


def test_python_2_only_returns_empty_or_none():
    result = infer_target_version(_pp("<3"))
    assert not result


def test_invalid_specifier_returns_none():
    assert infer_target_version(_pp("not a version")) is None


def test_garbage_operator_returns_none():
    assert infer_target_version(_pp("=>>3.8")) is None


def test_empty_string_returns_none_or_list():
    result = infer_target_version(_pp(""))
    assert result is None or isinstance(result, list)


def test_result_elements_are_target_versions():
    result = infer_target_version(_pp(">=3.7"))
    assert all(isinstance(v, TargetVersion) for v in result)


def test_project_not_dict_raises():
    with pytest.raises(AttributeError):
        infer_target_version({"project": "nope"})
