from blib2to3.pgen2.literals import test
import json
import pytest


def test_test_01_normal_example():
    result = test()
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'
