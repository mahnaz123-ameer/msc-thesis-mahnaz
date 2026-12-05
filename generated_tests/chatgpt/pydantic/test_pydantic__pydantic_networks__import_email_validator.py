from pydantic.networks import import_email_validator
import json
import pytest


def test_import_email_validator_01_normal_example():
    result = import_email_validator()
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'
