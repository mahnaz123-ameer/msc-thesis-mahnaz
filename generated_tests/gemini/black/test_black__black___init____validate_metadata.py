import pytest
from black import validate_metadata
from black.report import NothingChanged


def test_validate_metadata_python_language():
    nb = {"metadata": {"language_info": {"name": "python"}}}
    assert validate_metadata(nb) is None


def test_validate_metadata_empty_dict():
    assert validate_metadata({}) is None


def test_validate_metadata_missing_language_info():
    assert validate_metadata({"metadata": {}}) is None


def test_validate_metadata_missing_name():
    assert validate_metadata({"metadata": {"language_info": {}}}) is None


def test_validate_metadata_none_language_name():
    assert validate_metadata({"metadata": {"language_info": {"name": None}}}) is None


def test_validate_metadata_non_python_raises_nothing_changed():
    nb = {"metadata": {"language_info": {"name": "r"}}}
    with pytest.raises(NothingChanged):
        validate_metadata(nb)


def test_validate_metadata_case_sensitive_non_python():
    nb = {"metadata": {"language_info": {"name": "Python"}}}
    with pytest.raises(NothingChanged):
        validate_metadata(nb)


def test_validate_metadata_invalid_input_raises():
    with pytest.raises(AttributeError):
        validate_metadata(None)  # type: ignore[arg-type]
