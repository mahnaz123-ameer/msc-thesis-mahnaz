import pytest
from black.files import infer_target_version
from black.mode import TargetVersion


def test_infer_target_version_exact_version():
    data = {"project": {"requires-python": "==3.11"}}
    assert infer_target_version(data) == [TargetVersion.PY311]


def test_infer_target_version_specifier_range():
    data = {"project": {"requires-python": ">=3.11"}}
    result = infer_target_version(data)
    assert result is not None
    assert TargetVersion.PY311 in result
    assert TargetVersion.PY310 not in result


def test_infer_target_version_missing_project():
    assert infer_target_version({}) is None


def test_infer_target_version_missing_requires_python():
    assert infer_target_version({"project": {"name": "demo"}}) is None


def test_infer_target_version_invalid_specifier():
    assert infer_target_version({"project": {"requires-python": "not-a-version!!!"}}) is None


def test_infer_target_version_invalid_input_type():
    with pytest.raises(AttributeError):
        infer_target_version(None)  # type: ignore[arg-type]
