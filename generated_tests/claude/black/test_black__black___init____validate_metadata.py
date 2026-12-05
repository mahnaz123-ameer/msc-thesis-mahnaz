import pytest

from black import validate_metadata
from black.report import NothingChanged


def test_validate_metadata_python_language_ok():
    nb = {"metadata": {"language_info": {"name": "python"}}}
    assert validate_metadata(nb) is None


def test_validate_metadata_empty_notebook_ok():
    assert validate_metadata({}) is None


def test_validate_metadata_empty_metadata_ok():
    assert validate_metadata({"metadata": {}}) is None


def test_validate_metadata_empty_language_info_ok():
    assert validate_metadata({"metadata": {"language_info": {}}}) is None


def test_validate_metadata_language_name_none_ok():
    nb = {"metadata": {"language_info": {"name": None}}}
    assert validate_metadata(nb) is None


def test_validate_metadata_other_keys_ignored():
    nb = {
        "cells": [],
        "metadata": {"kernelspec": {"name": "R"}, "language_info": {"name": "python"}},
        "nbformat": 4,
    }
    assert validate_metadata(nb) is None


def test_validate_metadata_kernelspec_only_ok():
    nb = {"metadata": {"kernelspec": {"language": "julia"}}}
    assert validate_metadata(nb) is None


@pytest.mark.parametrize("lang", ["R", "julia", "scala", "javascript", "ruby"])
def test_validate_metadata_non_python_raises(lang):
    nb = {"metadata": {"language_info": {"name": lang}}}
    with pytest.raises(NothingChanged):
        validate_metadata(nb)


def test_validate_metadata_case_sensitive():
    nb = {"metadata": {"language_info": {"name": "Python"}}}
    with pytest.raises(NothingChanged):
        validate_metadata(nb)


def test_validate_metadata_python3_is_not_python():
    nb = {"metadata": {"language_info": {"name": "python3"}}}
    with pytest.raises(NothingChanged):
        validate_metadata(nb)


def test_validate_metadata_empty_string_name_raises():
    nb = {"metadata": {"language_info": {"name": ""}}}
    with pytest.raises(NothingChanged):
        validate_metadata(nb)


def test_validate_metadata_suppresses_context():
    nb = {"metadata": {"language_info": {"name": "R"}}}
    with pytest.raises(NothingChanged) as exc:
        validate_metadata(nb)
    assert exc.value.__cause__ is None
    assert exc.value.__suppress_context__ is True


def test_validate_metadata_does_not_mutate():
    nb = {"metadata": {"language_info": {"name": "python"}}}
    before = {"metadata": {"language_info": {"name": "python"}}}
    validate_metadata(nb)
    assert nb == before


def test_validate_metadata_metadata_none_raises_attribute_error():
    with pytest.raises(AttributeError):
        validate_metadata({"metadata": None})


def test_validate_metadata_non_mapping_raises():
    with pytest.raises(AttributeError):
        validate_metadata([])
