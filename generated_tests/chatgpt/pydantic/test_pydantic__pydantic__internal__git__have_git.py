from pydantic._internal._git import have_git
import json
import pytest


def test_have_git_01_normal_example():
    result = have_git()
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'true'
